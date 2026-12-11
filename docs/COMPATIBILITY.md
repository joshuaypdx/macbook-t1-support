# Fedora hardware compatibility for RC3.1

The installer targets MacBookPro13,2.

This version requires Fedora Workstation 45 x86_64 booted in UEFI mode from an external USB drive with a Btrfs root and the GRUB/BLS, boot and mounted EFI files on that drive. Keep the stock Fedora recovery entry. This build has no enrolled module signing key for Secure Boot enforcement.

The owner reported a successful RPM upgrade and menu maintenance during the paired T1 RC3.1 and eGPU Alpha 6.2 trial. Those checks did not cover a fresh installation or a new kernel migration.

[Installation](INSTALL.md) · [Physical test details](../fedora/ACCEPTANCE.md)
