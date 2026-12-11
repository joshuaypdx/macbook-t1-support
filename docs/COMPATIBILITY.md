# Hardware compatibility

## Ubuntu 26.04 LTS · 0.6.1 Beta

| Model identifier | Apple model | 0.6.1 install profile | Project hardware evidence |
| --- | --- | --- | --- |
| MacBookPro13,2 | 13-inch Late 2016, four Thunderbolt 3 ports | Full | v0.5.0 tested on Ubuntu 26.04.1, `7.0.0-43-generic`, from a Samsung T9 |
| MacBookPro13,3 | 15-inch Late 2016 | Experimental Touch Bar, optional audio and keyboard backlight, and stock Wi-Fi | Hardware-unverified by the project |
| MacBookPro14,2 | 13-inch Mid 2017, four Thunderbolt 3 ports | Experimental Touch Bar, optional audio and keyboard backlight, and board-checked Wi-Fi calibration when stock Wi-Fi fails | Hardware-unverified by the project |
| MacBookPro14,3 | 15-inch Mid 2017 | Experimental Touch Bar, optional audio and keyboard backlight, and stock Wi-Fi | Hardware-unverified by the project. The pinned upstream driver reports its own test on Ubuntu 26.04 with `7.0.0-27-generic`. |
| MacBookPro13,1 and MacBookPro14,1 | 13-inch, two Thunderbolt 3 ports | Ineligible | No T1 Touch Bar |
| All other model IDs | Includes T2 Macs and Apple silicon | Ineligible | Outside the allowlist |

The MacBookPro13,2 baseline recorded working Touch Bar, internal speakers, microphone, FaceTime HD camera, keyboard, trackpad and Wi-Fi. The same full integration remains model-restricted in 0.6.1. It uses the exact matching Ubuntu kernel source for audio and requires the original Broadcom hardware checks.

All profiles require Ubuntu 26.04 amd64, a `7.0.0-*-generic` kernel, a normally enumerated T1 iBridge (`05ac:8600`), and a compatible Secure Boot state. The Touch Bar preview also requires EFI boot and matching headers. It installs the shared iBridge/Touch Bar driver and its configuration. Because the camera uses the same bridge, test it after reboot. Run `mbp132-support testing` for independent audio trials on matching CS8409 subsystems and the MacBookPro14,2 calibration trial. Test stock Wi-Fi on all three preview models.

Model and driver references are available from [Apple](https://support.apple.com/en-us/108052), [libirecovery](https://github.com/libimobiledevice/libirecovery/commit/42f2c26463da466f42d207b9c0094df0d351d47a) and the [pinned Touch Bar source](https://github.com/AJ-dev-i60/t1-touchbar/tree/20d65c7b0fe6d05ea9734f869b27384a62de5109).

See the [Ubuntu installation and recovery guide](INSTALL.md).

## Fedora Workstation 45 · 0.9.0 RC5

| Model identifier | Fedora profile | Physical status |
| --- | --- | --- |
| MacBookPro13,2 | Full | RC5 upgrade and connected eGPU startup passed. |
| MacBookPro13,3 | Experimental Touch Bar, board-checked audio and keyboard backlight. Stock Wi-Fi. | Hardware-unverified. |
| MacBookPro14,2 | Experimental Touch Bar, board-checked audio and keyboard backlight. Board-checked Wi-Fi calibration when stock Wi-Fi fails. | Hardware-unverified. |
| MacBookPro14,3 | Experimental Touch Bar, board-checked audio and keyboard backlight. Stock Wi-Fi. | Hardware-unverified. |

Fresh installation, recovery boot and rollback, subsequent kernel migration, suspend/resume and the other models were outside the RC5 physical acceptance run. The installer checks the existing Fedora boot configuration and recovery entry on any ordinary installation medium.

[RC5 installation and test guide](../fedora/RC5-TEST.md) · [Physical acceptance record](../fedora/ACCEPTANCE.md) · [Recovery](../fedora/RECOVERY.md)
