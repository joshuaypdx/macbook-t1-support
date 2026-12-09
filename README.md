# MacBook T1 Support

MacBook T1 Support is a community project that helps Linux users set up the Touch Bar, internal audio and Broadcom Wi-Fi on select 2016–2017 MacBook Pro models with Apple’s T1 chip. Choose the installer for your distribution and check your exact Mac model before starting. Both downloads are public pre-releases.

## Ubuntu 26.04 LTS · 0.6.1 Beta

**[Download the DEB installer](https://github.com/joshuaypdx/macbook-t1-support/releases/download/v0.6.1-beta.1/mbp132-support_0.6.1_all.deb)** · [Release notes and checksums](https://github.com/joshuaypdx/macbook-t1-support/releases/tag/v0.6.1-beta.1)

[Installation and rollback](https://github.com/joshuaypdx/macbook-t1-support/blob/v0.6.1-beta.1/docs/INSTALL.md) · [Ubuntu compatibility](https://github.com/joshuaypdx/macbook-t1-support/blob/v0.6.1-beta.1/docs/COMPATIBILITY.md) · [Known issues](https://github.com/joshuaypdx/macbook-t1-support/blob/v0.6.1-beta.1/docs/KNOWN_ISSUES.md) · [Kernel updates](https://github.com/joshuaypdx/macbook-t1-support/blob/v0.6.1-beta.1/docs/UPDATES.md)

The full installation profile is available for **MacBookPro13,2**. Version 0.5.0 was physically tested on one of these Macs running Ubuntu 26.04.1 with kernel `7.0.0-43-generic` from a Samsung T9 SSD. Version 0.6.1 has offline test coverage and still needs fresh hardware testing. Keep a working fallback kernel and review the kernel update guide before removing older kernels.

## Fedora Workstation 45 · 0.9.0 RC3.2

**[Download the RPM installer](https://github.com/joshuaypdx/macbook-t1-support/releases/download/v0.9.0-rc.3.2/mbp132-support-0.9.0-0.3.rc3.3.fc45.noarch.rpm)** · [Release notes and checksums](https://github.com/joshuaypdx/macbook-t1-support/releases/tag/v0.9.0-rc.3.2)

[First-time setup and compatibility](https://github.com/joshuaypdx/macbook-t1-support/blob/v0.9.0-rc.3.2/fedora/README.md) · [RC3.2 upgrade and rollback](https://github.com/joshuaypdx/macbook-t1-support/blob/v0.9.0-rc.3.2/fedora/BOOT-MENU-GUIDE.md#upgrade-and-rollback) · [Known limitations and hardware test results](https://github.com/joshuaypdx/macbook-t1-support/blob/v0.9.0-rc.3.2/fedora/ACCEPTANCE.md) · [Recovery](https://github.com/joshuaypdx/macbook-t1-support/blob/v0.9.0-rc.3.2/fedora/RECOVERY.md)

Fedora targets **MacBookPro13,2** on Workstation 45 x86_64 with the documented external USB, Btrfs and GRUB/BLS layout. RC3.2 passed physical upgrade, boot-menu and connected eGPU startup checks on that model. Fresh installation remains open. Disconnected eGPU startup, stock Fedora startup and the new recovery submenu were deferred for RC3.2. An offline Fedora kernel update can require one additional restart for T1 kernel maintenance.

> [!WARNING]
> **Fedora T1 + eGPU suspend advisory.** Kernel panics were observed on a combined Fedora T1/eGPU setup after suspected suspend. The cause remains unconfirmed. Pending investigation, disable **Automatic Suspend** in **Settings → Power** for both battery and plugged-in use. [GNOME power settings help](https://help.gnome.org/gnome-help/power-autosuspend.html.en)

## MacBook compatibility

| Model | Ubuntu 0.6.1 Beta | Fedora 0.9.0 RC3.2 |
| --- | --- | --- |
| **MacBookPro13,2** · 13-inch Late 2016 | Full profile. Earlier Ubuntu release physically tested. | Target model. RC3.2 upgrade physically tested. |
| **MacBookPro13,3** · 15-inch Late 2016 | Preview. Touch Bar and optional audio trials, plus stock Wi-Fi testing. Hardware-unverified. | RC3.2 setup is restricted to MacBookPro13,2. |
| **MacBookPro14,2** · 13-inch Mid 2017 | Preview. Touch Bar and optional audio trials, plus a board-checked Wi-Fi calibration trial. Hardware-unverified. | RC3.2 setup is restricted to MacBookPro13,2. |
| **MacBookPro14,3** · 15-inch Mid 2017 | Preview. Touch Bar and optional audio trials, plus stock Wi-Fi testing. Hardware-unverified. | RC3.2 setup is restricted to MacBookPro13,2. |

The current Fedora RPM checks for MacBookPro13,2 before setup and expects the audio subsystem and Wi-Fi board from that profile. MacBookPro13,3, MacBookPro14,2 and MacBookPro14,3 are candidates for Fedora preview profiles. Ubuntu’s per-feature trials provide a starting point for adding those models. [Fedora RC3.2 hardware checks](https://github.com/joshuaypdx/macbook-t1-support/blob/v0.9.0-rc.3.2/fedora/hardware#L23-L26)

Macs without a T1 chip, including T2 Macs and Apple silicon models, are outside this project’s scope.

## Help and project resources

[Report a problem or share a test result](https://github.com/joshuaypdx/macbook-t1-support/issues/new/choose) · [Ubuntu troubleshooting](docs/TROUBLESHOOTING.md) · [Fedora recovery](https://github.com/joshuaypdx/macbook-t1-support/blob/v0.9.0-rc.3.2/fedora/RECOVERY.md) · [Separate eGPU project information](docs/EGPU.md)

Include your Mac model identifier, distribution, kernel version and installer version. Redact serial numbers, Wi-Fi MAC addresses and personal information from reports.

[Ubuntu source](src/) · [Fedora RC3.2 source](https://github.com/joshuaypdx/macbook-t1-support/tree/v0.9.0-rc.3.2/fedora) · [Contribute](CONTRIBUTING.md) · [Credits and licenses](NOTICE.md) · [Security](SECURITY.md)
