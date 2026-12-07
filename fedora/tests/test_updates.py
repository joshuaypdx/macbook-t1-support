"""Exercise the installed worker's state transitions with a temporary boot tree."""
import hashlib
import os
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
            return re.sub(r'(?<![\w$])/(system-update|etc|boot|var|run|sys|proc|usr/(?:libexec|src|lib/firmware))(?=/|\b)',
                          lambda m: str(self.root) + m[0], source)

        (self.lib/'updates-lib').write_text(sandbox((SRC/'updates-lib').read_text()))
        hardware = (SRC/'hardware').read_text().split('if [[ ${BASH_SOURCE[0]}')[0]
        (self.lib/'hardware').write_text(sandbox(hardware) + '''
base_check(){ :; }
check_boot_policy(){ :; }
getenvval(){ cat "$FIXTURE/$1" 2>/dev/null || true; }
running_health(){ [[ ${HEALTH:-ok} == ok ]] || fail 'injected health failure'; }
build_image(){ [[ ${BUILD:-ok} == ok ]] || fail 'injected compile failure'; echo image > "$IMG"; }
''')
        self.worker = self.lib / 'updates'
        self.worker.write_text(sandbox((SRC/'updates').read_text()))
        for name, body in {
            'uname': 'echo "$RUNNING"',
            'rpm': 'echo "$LATEST"',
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
        self.write(cache/'test', 'cached')
        self.write(cache/'SHA256SUMS', hashlib.sha256(b'cached').hexdigest()+'  test\n')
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

    def test_unrelated_default_and_foreign_release(self):
        self.write('saved_entry', 'another-entry')
        self.call('add', NEW)
        self.call('add', '7.4.0-1.fc46.x86_64')
        self.assertEqual(self.saved(), 'another-entry')
        self.assertFalse(self.candidate.exists())

    def test_prune_leaves_anchor_and_stock(self):
        self.call('add', NEW)
        self.write('saved_entry', self.new_id+TAG)
        self.call('remove', NEW)
        self.assertEqual(self.saved(), self.base_id+TAG)
        self.assertFalse(self.candidate.exists())
        self.assertTrue((self.root/f'boot/loader/entries/{self.new_id}.conf').exists())


if __name__ == '__main__':
    unittest.main()
