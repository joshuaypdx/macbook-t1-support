"""Exercise T1 cleanup with stock Fedora and both generations of eGPU."""
import os
from pathlib import Path
import subprocess
import tempfile
import unittest

LIB = Path(__file__).resolve().parents[1] / "updates-lib"
MID = "2cd816ddf6ce4e6a9d5818cb58a8f278"
ANCHOR = "7.3.7-300.fc45.x86_64"
FAILED = "7.3.8-300.fc45.x86_64"
PREVIOUS = "7.3.9-300.fc45.x86_64"
CURRENT = "7.3.10-300.fc45.x86_64"
TAG = "mbp132-alpha6"


def entry_id(kernel):
    return f"{MID}-{kernel}-{TAG}"


class MenuFixture(unittest.TestCase):
    def setUp(self):
        root = Path(self.enterContext(tempfile.TemporaryDirectory()))
        self.state = root / "state"
        self.entries = root / "entries"
        self.entries.mkdir()
        self.egpu = root / "egpu.cfg"
        for kernel in (ANCHOR, FAILED, PREVIOUS, CURRENT):
            state = self.state if kernel == ANCHOR else self.state / "updates" / kernel
            state.mkdir(parents=True, exist_ok=True)
            (state / "entry-id").write_text(entry_id(kernel))
            (state / ("failed" if kernel == FAILED else "kept")).touch()
            self.entry(kernel).write_text(
                f"title Original label\nlinux /vmlinuz-{kernel}\n"
                f"initrd /initramfs-{kernel}-{TAG}.img $tuned_initrd\n"
                "options root=UUID=fixture ro rhgb quiet mbp132_trial=alpha6\n"
            )
        (self.state / "original-id").write_text(f"{MID}-{ANCHOR}")
        self.stock = self.entries / "stock.conf"
        self.rescue = self.entries / "rescue.conf"
        for path in (self.stock, self.rescue):
            path.write_text("title Fedora native recovery\n")

    def entry(self, kernel):
        return self.entries / f"{entry_id(kernel)}.conf"

    def tidy(self, *, pending="", saved=entry_id(CURRENT), running=CURRENT):
        return subprocess.run(
            ["bash", "-eu", "-c", '''
source "${1%/*}/profiles"
source "$1"
TAG=mbp132-alpha6
BASE_STATE=$2
fail(){ echo "$*" >&2; exit 1; }
getenvval(){
  case "$1" in saved_entry) echo "$SAVED";; next_entry) echo "$PENDING";; esac
}
restorecon(){ :; }
tidy_menu "$3" "$RUNNING" "$4" "$5" "$6"
''', "tidy-fixture", str(LIB), str(self.state), MID, entry_id(CURRENT), str(self.entries), str(self.egpu)],
            env=dict(os.environ, SAVED=saved, PENDING=pending, RUNNING=running),
            capture_output=True, text=True, check=False,
        )

    def test_standalone_archives_only_old_failed_entry(self):
        before = self.entry(FAILED).read_bytes()
        self.assertEqual(self.tidy().returncode, 0)
        self.assertFalse(self.entry(FAILED).exists())
        self.assertEqual(self.entry(FAILED).with_suffix(".conf.disabled").read_bytes(), before)
        self.assertIn("Fedora with MacBook Pro T1 Support", self.entry(CURRENT).read_text())
        self.assertIn("MacBook T1 recovery", self.entry(PREVIOUS).read_text())
        self.assertTrue(self.entry(ANCHOR).is_file())
        self.assertEqual(self.stock.read_text(), "title Fedora native recovery\n")
        self.assertEqual(self.rescue.read_text(), "title Fedora native recovery\n")
        self.assertEqual(self.tidy().returncode, 0)

    def test_combined_install_preserves_an_egpu_initramfs_reference(self):
        self.egpu.write_text(f"initrd /initramfs-{FAILED}-{TAG}.img\n")
        self.assertEqual(self.tidy().returncode, 0)
        self.assertTrue(self.entry(FAILED).is_file())

    def test_pending_boot_blocks_mutation(self):
        original = self.entry(CURRENT).read_bytes()
        self.assertNotEqual(self.tidy(pending="mbp132-egpu-alpha1").returncode, 0)
        self.assertEqual(self.entry(CURRENT).read_bytes(), original)

    def test_running_saved_or_unowned_entries_are_preserved(self):
        self.assertEqual(self.tidy(running=FAILED).returncode, 0)
        self.assertEqual(self.tidy(saved=entry_id(FAILED)).returncode, 0)
        self.entry(FAILED).write_text("title Hand edited\n")
        self.assertEqual(self.tidy().returncode, 0)
        self.assertEqual(self.entry(FAILED).read_text(), "title Hand edited\n")
