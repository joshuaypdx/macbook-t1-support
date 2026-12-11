"""Check model and feature gates using disposable sysfs and ALSA fixtures."""
import re
from pathlib import Path
import subprocess
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]


class Profiles(unittest.TestCase):
    def setUp(self):
        self.root = Path(self.enterContext(tempfile.TemporaryDirectory()))
        self.lib = self.root / "profiles"
        self.lib.write_text(re.sub(r'(?<![\w$])/(sys|proc)(?=/)', str(self.root) + r'/\1',
                                   (ROOT / "profiles").read_text()))
        self.state = self.root / "state"
        self.model("MacBookPro14,2")

    def write(self, path, data):
        path = self.root / path
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(data + "\n")

    def model(self, model):
        self.write("sys/class/dmi/id/product_name", model)

    def shell(self, code, *, success=True):
        boot = '''
source "$1"
source "$2"
BASE_STATE=$3
fail(){ echo "$*" >&2; exit 1; }
lsusb(){ [[ ! -e "$BASE_STATE.no-bridge" ]]; }
module_policy_available(){ return 0; }
kernel_devel_ready(){ return 0; }
load_hardware_profile
'''
        result = subprocess.run(["bash", "-euo", "pipefail", "-c", boot + code,
                                 "profile-test", ROOT / "hardware-policy", self.lib, self.state],
                                text=True, capture_output=True, check=False)
        self.assertEqual(result.returncode == 0, success, result.stdout + result.stderr)
        return result.stdout + result.stderr

    def codec(self, subsystem, vendor="0x10138409"):
        self.write("proc/asound/card0/codec#0", f"Vendor Id: {vendor}\nSubsystem Id: {subsystem}")

    def board(self, address="0000:06:00.0", id_="0x0157"):
        for name, value in (("vendor", "0x14e4"), ("device", "0x43ba"),
                            ("subsystem_vendor", "0x106b"), ("subsystem_device", id_)):
            self.write(f"sys/bus/pci/devices/{address}/{name}", value)
        self.write(f"sys/bus/pci/devices/{address}/net/wlan-renamed/address", "02:00:00:00:00:01")

    def test_full_model_uses_renamed_wifi_and_skips_only_failed_features(self):
        self.model("MacBookPro13,2")
        self.board(address="0000:08:00.0")
        (self.root / "state.no-bridge").touch()
        output = self.shell('select_available_features; profile_wifi_interface; echo "${FEATURES[*]}"')
        self.assertIn("Skipping touchbar", output)
        self.assertIn("Skipping audio", output)
        self.assertEqual(output.splitlines()[-2:], ["wlan-renamed", "wifi"])

    def test_unsigned_modules_can_be_skipped_without_blocking_wifi(self):
        self.model("MacBookPro13,2")
        self.board()
        output = self.shell('module_policy_available(){ return 1; }; configure_features touchbar wifi; select_available_features; echo "${FEATURES[*]}"')
        self.assertIn("unsigned MacBook driver", output)
        self.assertEqual(output.splitlines()[-1], "wifi")

    def test_legacy_full_profile_needs_no_new_state(self):
        self.model("MacBookPro13,2")
        self.state.mkdir()
        self.assertEqual(self.shell('echo "$PROFILE:${FEATURES[*]}"; profile_sources').splitlines(),
                         ["full:touchbar audio wifi backlight", "audio", "touch", "wifi"])

    def test_preview_models_default_to_touchbar_only(self):
        for model in ("MacBookPro13,3", "MacBookPro14,2", "MacBookPro14,3"):
            with self.subTest(model=model):
                self.model(model)
                self.assertEqual(self.shell('echo "$PROFILE:${FEATURES[*]}"; profile_modules; profile_sources').splitlines(),
                                 ["preview:touchbar", "apple_ibridge", "apple_touchbar", "touch"])

    def test_no_support_on_unlisted_mac(self):
        self.model("MacBookPro15,1")
        self.assertIn("Unrecognized T1 Mac", self.shell("profile_modules", success=False))

    def test_audio_requires_matching_vendor_and_subsystem(self):
        for model, subsystem in (("MacBookPro13,3", "0x106b3900"), ("MacBookPro14,3", "0x106b3900"),
                                 ("MacBookPro14,2", "0x106b3600")):
            with self.subTest(model=model):
                self.model(model)
                self.codec(subsystem)
                self.assertEqual(self.shell('configure_features audio; check_feature_hardware; profile_modules').strip(),
                                 "snd_hda_codec_cs8409")
                self.codec(subsystem, vendor="0x12345678")
                self.assertIn("Expected Apple CS8409", self.shell("configure_features audio; check_feature_hardware",
                                                               success=False))
                wrong = "0x106b3600" if subsystem == "0x106b3900" else "0x106b3900"
                self.codec(wrong)
                self.shell("configure_features audio; check_feature_hardware", success=False)

    def test_wifi_calibration_requires_unique_14_2_board(self):
        self.board(id_="0x0000")
        self.shell("configure_features wifi; check_feature_hardware", success=False)
        self.board()
        self.assertEqual(self.shell("configure_features wifi; check_feature_hardware; profile_sources").strip(), "wifi")
        self.board(address="0000:07:00.0")
        self.shell("configure_features wifi; check_feature_hardware", success=False)
        for model in ("MacBookPro13,3", "MacBookPro14,3"):
            self.model(model)
            self.assertIn("Use stock Wi-Fi", self.shell("configure_features wifi", success=False))

    def test_backlight_requires_stock_controls(self):
        self.shell("configure_features backlight; check_feature_hardware", success=False)
        self.write("sys/class/leds/spi::kbd_backlight/max_brightness", "255")
        self.write("sys/class/leds/spi::kbd_backlight/brightness", "80")
        self.assertEqual(self.shell("configure_features backlight; check_feature_hardware; profile_sources"), "")

    def test_profile_reuse_and_cross_model_rejection(self):
        self.write("state/profile", "MacBookPro14,2 wifi audio")
        self.assertEqual(self.shell('echo "${FEATURES[*]}"; profile_sources').splitlines(),
                         ["wifi audio", "audio", "wifi"])
        self.model("MacBookPro13,3")
        self.assertIn("different Mac model", self.shell("profile_sources", success=False))

    def test_missing_preview_state_and_invalid_selections_fail(self):
        self.shell("configure_features unknown", success=False)
        self.shell("configure_features", success=False)
        self.shell("configure_features touchbar touchbar", success=False)
        self.state.mkdir()
        self.assertIn("no recorded hardware profile", self.shell("profile_sources", success=False))
