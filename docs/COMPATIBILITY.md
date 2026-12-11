# Fedora hardware compatibility for RC1

The installer targets MacBookPro13,2.

This version requires Fedora Workstation 45 x86_64 booted in UEFI mode from an external USB drive with a Btrfs root and the GRUB/BLS, boot and mounted EFI files on that drive. Keep the stock Fedora recovery entry. First-time setup requires kernel `7.3.7-300.fc45.x86_64`. This build has no enrolled module signing key for Secure Boot enforcement.

The RC1 acceptance record includes build-workspace checks and leaves on-device acceptance open.

[Installation](INSTALL.md) · [Physical test details](../fedora/ACCEPTANCE.md)
