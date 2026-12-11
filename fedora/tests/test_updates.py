"""Exercise the installed worker's state transitions with a temporary boot tree."""
import hashlib
import os
import pty
from pathlib import Path
import re
import subprocess
import tempfile
import unittest

SRC = Path(__file__).resolve().parents[1]
BASE = '7.3.7-300.fc45.x86_64'
NEW = '7.3.8-300.fc45.x86_64'
MID = 'a' * 32
TAG = '-mbp132-alpha6'


class UpdateTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.state = self.root / 'var/lib/mbp132-fedora-alpha6'
        self.candidate = self.state / 'updates' / NEW
        self.base_id = f'{MID}-{BASE}'
        self.new_id = f'{MID}-{NEW}'
        self.lib = self.root / 'usr/libexec/mbp132-support'
        self.lib.mkdir(parents=True)
        self.bin = self.root / 'test-bin'
        self.bin.mkdir()

        def sandbox(source):
            # Redirect all absolute data paths used by the scripts. OS and GRUB
            # probes below are fixtures; the production worker stays unmodified.
            return re.sub(r'(?<![\w$])/(system-update|etc|boot|var|run|sys|proc|usr/(?:libexec|src|lib/firmware|lib/sysimage))(?=/|\b)',
                          lambda m: str(self.root) + m[0], source)

        for name in ('updates-lib', 'profiles', 'hardware-policy'):
            (self.lib/name).write_text(sandbox((SRC/name).read_text()))
        hardware = (SRC/'hardware').read_text().split('if [[ ${BASH_SOURCE[0]}')[0]
        (self.lib/'hardware').write_text(sandbox(hardware) + '''
base_check(){ if [[ ${PREVIEW:-no} == yes ]]; then load_hardware_profile; fi; }
check_feature_hardware(){ :; }
check_boot_policy(){ :; }
kernel_devel_ready(){ [[ -s "$FIXTURE/usr/src/kernels/$K/Module.symvers" ]]; }
getenvval(){ cat "$FIXTURE/$1" 2>/dev/null || true; }
running_health(){ [[ ${HEALTH:-ok} == ok ]] || fail 'injected health failure'; }
build_image(){ [[ ${BUILD:-ok} == ok ]] || fail 'injected compile failure'; echo image > "$IMG"; printf "%s\\n" "${FEATURES[*]}" > "$STATE/built-features"; }
''')
        self.worker = self.lib / 'updates'
        self.worker.write_text(sandbox((SRC/'updates').read_text()))
        for name, body in {
            'uname': 'echo "$RUNNING"',
            'rpm': """case "$1:$2" in
                --eval:*) if [ "${2#*7.3.8}" != "$2" ] && [ "${2#*7.3.7}" != "$2" ]; then
                    case "$2" in *7.3.8*7.3.7*) echo true;; *) echo false;; esac
                else echo false; fi ;;
                -q:kernel-core) echo "$LATEST";;
                -q:kernel-core-*) test "$2" = "kernel-core-$LATEST";;
                *) exit 1;;
            esac""",
            'id': 'echo builder',
            'grub2-set-default': 'echo "$1" > "$FIXTURE/saved_entry"',
            'grub2-reboot': 'echo "$1" > "$FIXTURE/next_entry"',
            'grub2-editenv': 'rm -f "$FIXTURE/next_entry"',
            'restorecon': 'exit 0',
            'df': 'printf "Filesystem available\\nfixture 0 0 100000\\n"',
        }.items():
            cmd = self.bin / name
            cmd.write_text('#!/bin/sh\n' + body + '\n')
            cmd.chmod(0o755)
        self.write('etc/machine-id', MID)
        self.write('proc/cmdline', 'root=UUID=test')
        self.write('run/mbp132-fedora-installer.lock', '')
        self.write('var/tmp/placeholder', '')
        for key, value in [('kept', ''), ('entry-id', self.base_id+TAG),
                           ('original-id', self.base_id), ('build-uid', '1000')]:
            self.write(self.state/key, value)
        (self.state/'updates').mkdir()
        cache = self.root/'var/cache/mbp132-support'
        for name in ('audio.tar', 'touch.tar', 'wifi.tar'):
            self.write(cache/name, 'cached')
        self.write(cache/'SHA256SUMS', ''.join(
            f"{hashlib.sha256(b'cached').hexdigest()}  {name}\n"
            for name in ('audio.tar', 'touch.tar', 'wifi.tar')
        ))
        for k in [BASE, NEW]:
            entry = f'title Fedora\nlinux /vmlinuz-{k}\ninitrd /initramfs-{k}.img\noptions root=UUID=test ro\n'
            self.write(f'boot/loader/entries/{MID}-{k}.conf', entry)
            self.write(f'boot/vmlinuz-{k}', 'kernel')
            self.write(f'boot/initramfs-{k}.img', 'stock')
        self.write(f'boot/loader/entries/{self.base_id}{TAG}.conf', 'known good')
        self.write(f'boot/initramfs-{BASE}{TAG}.img', 'known good')
        for name in ['Module.symvers', 'Makefile']:
            self.write(f'usr/src/kernels/{NEW}/{name}', 'header')
        self.write('usr/lib/firmware/mbp132-alpha6/brcm/brcmfmac43602-pcie.txt',
                   'macaddr=02:00:00:00:00:01\n')
        self.write('saved_entry', self.new_id)

    def write(self, path, content):
        p = self.root / path
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(content)

    def call(self, *args, ok=True, **variables):
        env = dict(os.environ, PATH=str(self.bin)+':'+os.environ['PATH'],
                   FIXTURE=str(self.root), RUNNING=BASE, LATEST=NEW)
        env.update(variables)
        p = subprocess.run(['bash', self.worker, *args], env=env, text=True,
                           stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        self.assertEqual(p.returncode == 0, ok, p.stdout)

    def saved(self):
        return (self.root/'saved_entry').read_text().strip()

    def test_stock_options_are_copied_and_existing_file_preserved(self):
        boot = self.root/'etc/kernel/cmdline'
        env = dict(os.environ, PATH=str(self.bin)+':'+os.environ['PATH'])
        command = ['bash', '-ec', 'source "$1"; ORIGINAL=$2; prepare_stock_options',
                   'test', str(self.lib/'hardware'), self.base_id]
        self.assertEqual(subprocess.run(command, env=env).returncode, 0)
        self.assertEqual(boot.read_text().strip(), 'root=UUID=test ro')
        boot.write_text('root=UUID=test ro quiet\n')
        self.assertEqual(subprocess.run(command, env=env).returncode, 0)
        self.assertTrue(boot.read_text().endswith('quiet\n'))
        boot.write_text('root=UUID=test mbp132_trial=alpha6\n')
        self.assertNotEqual(subprocess.run(command, env=env, capture_output=True).returncode, 0)

    def test_health_and_repeated_events(self):
        self.call('add', NEW)
        self.assertEqual(self.saved(), self.base_id+TAG)
        self.assertEqual((self.root/'next_entry').read_text().strip(), self.new_id+TAG)
        (self.root/'next_entry').unlink()
        self.call('scan')  # failed to boot; never rearm the consumed one-shot
        self.assertFalse((self.root/'next_entry').exists())
        self.write('proc/cmdline', 'root=UUID=test mbp132_trial=alpha6')
        self.call('scan', ok=False, RUNNING=NEW, HEALTH='fail')
        self.assertEqual(self.saved(), self.base_id+TAG)
        self.call('scan', RUNNING=NEW)
        self.assertEqual(self.saved(), self.new_id+TAG)
        self.call('scan', RUNNING=NEW)
        self.assertFalse((self.root/'next_entry').exists())

    def test_preview_migration_retains_its_selected_features(self):
        self.write('sys/class/dmi/id/product_name', 'MacBookPro14,3\n')
        self.write(self.state/'profile', 'MacBookPro14,3 touchbar\n')
        self.write('var/cache/mbp132-support/SHA256SUMS',
                   hashlib.sha256(b'cached').hexdigest()+'  touch.tar\n')
        self.call('add', NEW, PREVIEW='yes')
        self.assertEqual((self.candidate/'built-features').read_text().strip(), 'touchbar')
        alternate = self.root/f'boot/loader/entries/{self.new_id}{TAG}.conf'
        self.assertIn('Experimental MacBook T1 test', alternate.read_text())
        self.assertNotIn('firmware_class.path', alternate.read_text())
        self.assertNotIn('acpi_backlight=native', alternate.read_text())
        self.assertEqual(self.saved(), self.base_id+TAG)
        (self.root/'next_entry').unlink()
        self.write('proc/cmdline', 'root=UUID=test mbp132_trial=alpha6')
        self.call('scan', PREVIEW='yes', RUNNING=NEW, HEALTH='fail', ok=False)
        self.assertEqual(self.saved(), self.base_id+TAG)
        self.call('scan', PREVIEW='yes', RUNNING=NEW)
        self.assertEqual(self.saved(), self.new_id+TAG)
        self.assertIn('T1 Support (experimental)', alternate.read_text())

    def test_preview_on_another_model_does_not_touch_grub(self):
        self.write('sys/class/dmi/id/product_name', 'MacBookPro13,3\n')
        self.write(self.state/'profile', 'MacBookPro14,3 touchbar\n')
        self.call('add', NEW, PREVIEW='yes', ok=False)
        self.assertEqual(self.saved(), self.new_id)
        self.assertFalse(self.candidate.exists())

    def test_failed_build_and_explicit_retry(self):
        self.call('add', NEW, BUILD='fail', ok=False)
        self.assertTrue((self.candidate/'failed').exists())
        self.assertEqual(self.saved(), self.base_id+TAG)
        self.call('scan')
        self.assertFalse((self.root/'next_entry').exists())
        self.call('retry')
        self.assertTrue((self.candidate/'ready').exists())

    def test_offline_and_missing_headers(self):
        self.write('system-update', 'pending')
        self.call('add', NEW, ok=False)
        self.assertEqual(self.saved(), self.base_id+TAG)
        (self.root/'system-update').unlink()
        (self.root/f'usr/src/kernels/{NEW}/Module.symvers').unlink()
        self.call('scan', ok=False)
        self.assertFalse((self.root/'next_entry').exists())

    def offline_check(self, state=None, consent=None, replacement=None, trigger=False, mode="offer"):
        path = self.root/'usr/lib/sysimage/libdnf5/offline/offline-transaction-state.toml'
        status_file = self.root/'offline-status'
        if state is not None:
            self.write(path, 'fixture transaction')
            self.write(status_file, state)
        if trigger:
            (self.root/'system-update').symlink_to(self.root/'foreign-updater')
        dnf = self.bin/'dnf5'
        dnf.write_text("""#!/bin/sh
set -eu
test "$LC_ALL" = C
echo "$2" >> "$FIXTURE/dnf-calls"
case "$2" in
  status)
    cat "$FIXTURE/offline-status"
    if [ -n "$REPLACEMENT" ]; then
      printf '%s\n' "$REPLACEMENT" > "$FIXTURE/offline-status"
    fi
    ;;
  clean) rm -- "$OFFLINE_STATE" ;;
  *) exit 1 ;;
esac
""")
        dnf.chmod(0o755)
        env = dict(os.environ, PATH=f'{self.bin}:{os.environ["PATH"]}', FIXTURE=str(self.root),
                   OFFLINE_STATE=str(path), REPLACEMENT=replacement or '')
        command = ['bash', '-ec', 'source "$1"; check_offline "$2"', 'test',
                   str(self.lib/'hardware'), mode]
        if consent is None:
            result = subprocess.run(command, env=env, stdin=subprocess.DEVNULL,
                                    capture_output=True, text=True, timeout=10)
        else:
            master, slave = pty.openpty()
            try:
                os.write(master, (consent+'\n').encode())
                result = subprocess.run(command, env=env, stdin=slave,
                                        capture_output=True, text=True, timeout=10)
            finally:
                os.close(slave)
                os.close(master)
        call_log = self.root/'dnf-calls'
        return result, path, call_log.read_text().splitlines() if call_log.exists() else []

    def test_no_offline_transaction(self):
        result, path, calls = self.offline_check()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertFalse(path.exists())
        self.assertEqual(calls, [])

    def test_valid_pending_transaction_never_offers_cleanup(self):
        result, path, calls = self.offline_check(
            'An offline transaction was initiated by the following command:', 'CLEAR STALE')
        self.assertNotEqual(result.returncode, 0)
        self.assertIn('valid offline update is pending', result.stderr)
        self.assertTrue(path.exists())
        self.assertEqual(calls, ['status'])

    def test_stale_transaction_clears_with_explicit_consent(self):
        result, path, calls = self.offline_check(self.STALE, 'CLEAR STALE')
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertFalse(path.exists())
        self.assertEqual(calls, ['status', 'status', 'clean'])

    def test_stale_transaction_preserved_when_declined(self):
        result, path, calls = self.offline_check(self.STALE, 'no')
        self.assertNotEqual(result.returncode, 0)
        self.assertTrue(path.exists())
        self.assertEqual(calls, ['status'])

    def test_stale_transaction_preserved_if_replaced_while_waiting(self):
        result, path, calls = self.offline_check(
            self.STALE, 'CLEAR STALE',
            replacement='An offline transaction was initiated by the following command:')
        self.assertNotEqual(result.returncode, 0)
        self.assertTrue(path.exists())
        self.assertEqual(calls, ['status', 'status'])

    def test_stale_transaction_preserved_with_boot_trigger(self):
        result, path, calls = self.offline_check(self.STALE, 'CLEAR STALE', trigger=True)
        self.assertNotEqual(result.returncode, 0)
        self.assertTrue(path.exists())
        self.assertEqual(calls, ['status'])

    def test_automatic_hook_does_not_invoke_dnf(self):
        result, path, calls = self.offline_check(self.STALE, mode='')
        self.assertNotEqual(result.returncode, 0)
        self.assertTrue(path.exists())
        self.assertEqual(calls, [])

    STALE = ('The system has been modified since the offline transaction was prepared. '
             'The offline transaction initiated by the following command is no longer valid:')

    def test_unrelated_default_and_foreign_release(self):
        self.write('saved_entry', 'another-entry')
        self.call('add', NEW)
        self.call('add', '7.4.0-1.fc46.x86_64')
        self.assertEqual(self.saved(), 'another-entry')
        self.assertFalse(self.candidate.exists())

    def test_stock_cleanup_request_suspends_automatic_staging(self):
        (self.state/'remove-on-stock').touch()
        self.call('add', NEW)
        self.assertEqual(self.saved(), self.new_id)
        self.assertFalse(self.candidate.exists())
        self.assertFalse((self.root/'next_entry').exists())

    def test_prune_leaves_anchor_and_stock(self):
        self.call('add', NEW)
        self.write('saved_entry', self.new_id+TAG)
        self.call('remove', NEW)
        self.assertEqual(self.saved(), self.base_id+TAG)
        self.assertFalse(self.candidate.exists())
        self.assertTrue((self.root/f'boot/loader/entries/{self.new_id}.conf').exists())


if __name__ == '__main__':
    unittest.main()
