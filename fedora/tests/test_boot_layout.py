"""Boot-layout checks against independent root, boot and EFI fixtures."""
from pathlib import Path
import os
import subprocess
import tempfile
import unittest


SRC = Path(__file__).resolve().parents[1]
UUID = "01234567-89ab-cdef-0123-456789abcdef"


class BootLayoutTests(unittest.TestCase):
    def setUp(self):
        root = Path(self.enterContext(tempfile.TemporaryDirectory()))
        self.boot = root / "boot"
        grub = self.boot / "grub2"
        grub.mkdir(parents=True)
        (self.boot / "loader/entries").mkdir(parents=True)
        (grub / "grubenv").write_text("fixture\n")
        (grub / "grub.cfg").write_text(
            'set default="${saved_entry}"\nsave_env next_entry\nblscfg\n'
        )
        self.stub = self.boot / "efi/EFI/fedora/grub.cfg"
        self.stub.parent.mkdir(parents=True)
        self.stub.write_text(
            f"search --no-floppy --fs-uuid --set=dev {UUID}\n"
            "set prefix=($dev)/grub2\nconfigfile $prefix/grub.cfg\n"
        )
        hardware = (SRC / "hardware").read_text()
        self.probe = root / "check"
        self.probe.write_text(hardware[:hardware.index("module_policy_available(){")] + """
findmnt(){
    case "$2" in OPTIONS) echo rw,relatime;; TARGET) echo "$boot";;
      TARGET,FSTYPE) echo "$boot/efi vfat";; *) return 1;; esac
}
grub2-probe(){
    case "$1" in --target=fs_uuid) echo "$BOOT_UUID";; --target=abstraction) echo "$LAYER";;
      --target=fs) echo ext2;; *) return 1;; esac
}
blkid(){ printf '%s\\n' "$DEVICES"; }
grub2-editenv(){ echo "$GRUBENV"; }
boot=$1
check_boot_layout "$boot"
""")

    def check(self, expected=None, **kwargs):
        env = dict(os.environ, BOOT_UUID=UUID, DEVICES="/dev/nvme0n1p2", LAYER="", GRUBENV="")
        env.update(kwargs)
        result = subprocess.run(["bash", self.probe, self.boot], env=env, text=True,
                                capture_output=True, check=False)
        if expected is None:
            self.assertEqual(result.returncode, 0, result.stderr)
        else:
            self.assertNotEqual(result.returncode, 0)
            self.assertIn(expected, result.stderr)

    def test_no_root_filesystem_or_transport_probe(self):
        self.check()

    def test_foreign_esp_target_is_refused(self):
        self.stub.write_text(self.stub.read_text().replace(UUID, "0000-0000"))
        self.check("Cannot match")

    def test_duplicate_boot_uuid_is_refused(self):
        self.check("multiple devices", DEVICES="/dev/nvme0n1p2\n/dev/sda2")

    def test_grub_environment_on_unverified_layer_is_refused(self):
        self.check("One-time recovery", LAYER="lvm")

    def test_default_bls_directory_is_allowed_but_custom_env_is_refused(self):
        self.check(GRUBENV="blsdir=/loader/entries")
        self.check("custom GRUB", GRUBENV="env_block=/EFI/fedora/grubenv")

