"""Run the installed workflow with controlled boot and hardware probes."""
import os
from pathlib import Path
import pty
import subprocess
import tempfile
import unittest

SRC = Path(__file__).resolve().parents[1]
KERNEL = '7.3.8-300.fc45.x86_64'


class WorkflowTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.state = self.root / 'state'
        script = (SRC/'workflow').read_text()
        script = script.replace('/proc/cmdline', str(self.root/'cmdline'))
        (self.root/'workflow').write_text(script)
        (self.root/'cmdline').touch()
        self.calls = self.root/'calls'
        self.harness = self.root/'harness'
        self.harness.write_text('''set -euo pipefail
source "$FIXTURE/workflow"
VERSION=0.9.0-rc.3
STATE=$FIXTURE/state; BASE_STATE=$STATE; K=$RUNNING
fail(){ echo "$*" >&2; exit 1; }
log(){ echo "$*" >> "$FIXTURE/calls"; }
valid_release(){ [[ $1 == 7.3.8-300.fc45.x86_64 ]]; }
base_check(){ log preflight; }
load_hardware_profile(){ :; }
check_boot_policy(){ log secure-boot-check; }
check_offline(){ log "offline:$*"; }
trial(){ log "prepare:$K"; }
keep(){ log "keep:$*"; }
rollback(){ log "cleanup:$*"; }
retry(){ log retry; }
recover_failed_trial(){ log recover; [[ $RECOVER == yes ]]; }
state_check(){ [[ -f $STATE/original-id ]] || fail 'Invalid state'; }
ids(){ state_check; ID=trial; ORIGINAL=stock; TARGET=7.3.8-300.fc45.x86_64; IMG=$STATE/image; ENTRY=$STATE/entry-id; }
stock_files(){ log stock-files; }
getenvval(){ [[ $1 != next_entry ]] || cat "$FIXTURE/next" 2>/dev/null || true; }
grub2-reboot(){ echo "$1" > "$FIXTURE/next"; log "next:$1"; }
running_health(){ log verify; [[ $HEALTH == yes ]] || fail 'Verification failed'; }
arm_initial_trial(){ log arm-trial; }
systemctl(){ log "systemctl:$*"; }
retention_active(){ return 0; }
report(){ log diagnostics; }
fallback_id(){ echo known-good; }
sync(){ :; }
guided_workflow
''')

    def initialize(self, *, ready=True, kept=False, active=False):
        self.state.mkdir()
        for name in ['original-id', 'entry-id', 'image', 'build-uid']:
            (self.state/name).write_text('fixture')
        for name, present in [('ready', ready), ('kept', kept)]:
            if present:
                (self.state/name).touch()
        if active:
            (self.root/'cmdline').write_text('mbp132_trial=alpha6')

    def invoke(self, choices, *, ok=True, health='yes', recover='yes'):
        self.calls.write_text('')
        env = dict(os.environ, FIXTURE=str(self.root), HEALTH=health, RECOVER=recover, RUNNING=KERNEL)
        master, slave = pty.openpty()
        try:
            os.write(master, choices.encode())
            result = subprocess.run(['bash', self.harness], env=env, stdin=slave,
                                    capture_output=True, text=True, timeout=10)
        finally:
            os.close(slave)
            os.close(master)
        self.assertEqual(result.returncode == 0, ok, result.stdout + result.stderr)
        return self.calls.read_text().splitlines(), result.stdout + result.stderr

    def test_fresh_launch_runs_preflight_and_stages_current_kernel(self):
        calls, output = self.invoke('y\n')
        self.assertEqual(calls, ['preflight', 'offline:offer', 'prepare:'+KERNEL])
        self.assertNotIn('complete Fedora updates and restart', output)

    def test_verified_trial_can_be_kept_directly(self):
        self.initialize(active=True)
        calls, output = self.invoke('1\n')
        self.assertIn('passed verification', output)
        self.assertIn('Keep this setup', output)
        self.assertIn('Restore original setup', output)
        self.assertEqual(calls, ['verify', 'preflight', 'secure-boot-check', 'offline:offer', 'keep:confirmed'])

    def test_failed_verification_prevents_approval(self):
        self.initialize(active=True)
        calls, _ = self.invoke('1\n', health='no', ok=False)
        self.assertEqual(calls, ['verify'])

    def test_rejected_trial_reboots_to_stock_then_cleans_up(self):
        self.initialize(active=True)
        calls, _ = self.invoke('2\ny\n', health='no')
        self.assertEqual(calls[-2:], ['next:stock', 'systemctl:reboot'])
        self.assertTrue((self.state/'remove-on-stock').exists())
        (self.root/'cmdline').write_text('')
        calls, _ = self.invoke('0\n')
        self.assertEqual(calls, ['preflight', 'offline:offer', 'cleanup:confirmed'])

    def test_more_testing_schedules_a_single_boot_without_approval(self):
        self.initialize(active=True)
        calls, _ = self.invoke('3\nn\n')
        self.assertEqual(calls, ['verify', 'preflight', 'secure-boot-check', 'offline:offer', 'arm-trial'])

    def test_stock_after_trial_can_retry_diagnose_or_remove(self):
        self.initialize()
        calls, message = self.invoke('1\nn\n')
        self.assertIn('no longer running', message)
        self.assertEqual(calls[-1], 'retry')
        self.assertEqual(self.invoke('2\n')[0][-1], 'diagnostics')
        self.assertEqual(self.invoke('3\ny\n')[0][-1], 'cleanup:confirmed')

    def test_failed_preparation_retries_only_after_safe_recovery(self):
        self.initialize(ready=False)
        calls, _ = self.invoke('1\n')
        self.assertEqual(calls[-2:], ['recover', 'prepare:'+KERNEL])
        calls, _ = self.invoke('1\n', ok=False, recover='no')
        self.assertEqual(calls[-1], 'recover')

    def test_permanent_installation_shows_health_without_reconfirmation(self):
        self.initialize(kept=True, active=True)
        calls, output = self.invoke('1\n')
        self.assertIn('Hardware support is installed', output)
        self.assertIn('Try the Touch Bar', output)
        self.assertEqual(calls, ['verify', 'systemctl:is-enabled --quiet mbp132-updates.timer'])
        self.assertEqual(self.invoke('2\n')[0][-1], 'diagnostics')
        self.assertEqual(self.invoke('3\ny\nn\n')[0][-1], 'next:stock')

    def test_permanent_installation_boots_known_good_for_testing(self):
        self.initialize(kept=True)
        calls, _ = self.invoke('1\ny\nn\n')
        self.assertEqual(calls[-1], 'next:known-good')

    def test_legacy_and_dynamic_anchor_record(self):
        state = self.root/'anchor'
        state.mkdir()
        original = state/'original-id'
        original.write_text('a'*32+'-7.3.7-300.fc45.x86_64\n')
        command = ['bash', '-ec', 'source "$1"; anchor_kernel "$2"', 'test', SRC/'updates-lib', state]
        self.assertEqual(subprocess.check_output(command, text=True).strip(), '7.3.7-300.fc45.x86_64')
        original.write_text('a'*32+'-'+KERNEL+'\n')
        (state/'kernel').write_text(KERNEL+'\n')
        self.assertEqual(subprocess.check_output(command, text=True).strip(), KERNEL)
        (state/'kernel').write_text('7.3.7-300.fc45.x86_64\n')
        self.assertNotEqual(subprocess.run(command).returncode, 0)


if __name__ == '__main__':
    unittest.main()
