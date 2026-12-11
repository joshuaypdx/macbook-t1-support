# Fedora hardware compatibility for RC3.2

The installer targets MacBookPro13,2.

This version requires Fedora Workstation 45 x86_64 booted in UEFI mode from an external USB drive with a Btrfs root and the GRUB/BLS, boot and mounted EFI files on that drive. Keep the stock Fedora recovery entry. This build has no enrolled module signing key for Secure Boot enforcement.

The RPM upgrade, boot labels, configured default and connected eGPU startup passed on MacBookPro13,2. Stock Fedora startup, disconnected startup and recovery through the proposed submenu were deferred.

[Installation](INSTALL.md) · [Physical test details](../fedora/ACCEPTANCE.md)
