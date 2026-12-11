# Fedora hardware compatibility for RC4

MacBookPro13,2 has the full profile. MacBookPro13,3, MacBookPro14,2 and MacBookPro14,3 have experimental per-feature profiles. Start with Touch Bar on experimental models. Optional audio requires a matching codec and Apple subsystem. Only the matching MacBookPro14,2 board can try Wi-Fi calibration after stock Wi-Fi fails. Use stock Wi-Fi on the 15-inch models.

This version requires Fedora Workstation 45 x86_64 booted in UEFI mode from an external USB drive with a Btrfs root and the GRUB/BLS, boot and mounted EFI files on that drive. Keep the stock Fedora recovery entry. This build has no enrolled module signing key for Secure Boot enforcement.

The in-place upgrade and connected eGPU startup passed on MacBookPro13,2. The three experimental model profiles, fresh installation, recovery boot, subsequent kernel migration and suspend/resume remained open.

[Installation](INSTALL.md) · [Physical test details](../fedora/ACCEPTANCE.md)
