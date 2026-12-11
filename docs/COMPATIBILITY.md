# Fedora hardware compatibility for RC5

MacBookPro13,2 has the full profile. MacBookPro13,3, MacBookPro14,2 and MacBookPro14,3 have experimental per-feature profiles. Start with Touch Bar on experimental models. Optional audio requires a matching codec and Apple subsystem. Only the matching MacBookPro14,2 board can try Wi-Fi calibration after stock Wi-Fi fails. Use stock Wi-Fi on the 15-inch models.

RC5 requires Fedora Workstation 45 x86_64 booted in UEFI mode with verifiable Fedora GRUB/BLS files and a working stock recovery entry. See the [RC5 guide](../fedora/RC5-TEST.md) for the boot filesystem requirements. This build has no enrolled module signing key for Secure Boot enforcement.

The RC4-to-RC5 upgrade and connected eGPU startup passed on MacBookPro13,2. Fresh hardware installation, recovery boot, subsequent kernel migration and the three experimental model profiles were outside that run.

[Installation](INSTALL.md) · [Physical test details](../fedora/ACCEPTANCE.md)
