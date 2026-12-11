# MacBook T1 Support

MacBook T1 Support is a community project that helps Linux users set up the Touch Bar, internal audio and Broadcom Wi-Fi on select 2016–2017 MacBook Pro models with Apple’s T1 chip. Choose the installer for your distribution and check your exact Mac model before starting. Both downloads are public pre-releases.

## Ubuntu 26.04 LTS · 0.6.1 Beta

**[Download the DEB installer](https://github.com/joshuaypdx/macbook-t1-support/releases/download/v0.6.1-beta.1/mbp132-support_0.6.1_all.deb)** · [Release notes and checksums](https://github.com/joshuaypdx/macbook-t1-support/releases/tag/v0.6.1-beta.1)

[Installation and rollback](https://github.com/joshuaypdx/macbook-t1-support/blob/main/docs/INSTALL.md) · [Ubuntu compatibility](https://github.com/joshuaypdx/macbook-t1-support/blob/v0.6.1-beta.1/docs/COMPATIBILITY.md) · [Known issues](https://github.com/joshuaypdx/macbook-t1-support/blob/main/docs/KNOWN_ISSUES.md) · [Kernel updates](https://github.com/joshuaypdx/macbook-t1-support/blob/v0.6.1-beta.1/docs/UPDATES.md)

The full installation profile is available for **MacBookPro13,2**. Version 0.5.0 was physically tested on one of these Macs running Ubuntu 26.04.1 with kernel `7.0.0-43-generic`. The test system used a Samsung T9 SSD. Version 0.6.1 has offline test coverage and still needs fresh hardware testing. Keep a working fallback kernel and review the kernel update guide before removing older kernels.

## Fedora Workstation 45 · 0.9.0 RC5

**[Download the RPM installer](https://github.com/joshuaypdx/macbook-t1-support/releases/download/v0.9.0-rc.5/mbp132-support-0.9.0-0.5.rc5.fc45.noarch.rpm)** · [Pre-release notes and checksums](https://github.com/joshuaypdx/macbook-t1-support/releases/tag/v0.9.0-rc.5)

[Installation and test guide](https://github.com/joshuaypdx/macbook-t1-support/blob/v0.9.0-rc.5/fedora/RC5-TEST.md) · [Physical acceptance and known issues](https://github.com/joshuaypdx/macbook-t1-support/blob/v0.9.0-rc.5/fedora/ACCEPTANCE.md) · [RC3.2 known-good recovery release](https://github.com/joshuaypdx/macbook-t1-support/releases/tag/v0.9.0-rc.3.2)

The full profile passed physical upgrade and connected eGPU startup checks on **MacBookPro13,2**. The other three T1 models have guarded experimental profiles and await hardware testing. Fresh installation, recovery boot and rollback, a subsequent kernel migration, and suspend/resume also were outside the RC5 acceptance run.

> [!WARNING]
> **Fedora T1 + eGPU suspend advisory.** Kernel panics were observed on a combined Fedora T1/eGPU setup after suspected suspend. The cause remains unconfirmed. Pending investigation, disable **Automatic Suspend** in **Settings → Power** for both battery and plugged-in use. [GNOME power settings help](https://help.gnome.org/gnome-help/power-autosuspend.html.en)

## MacBook compatibility

| Model | Ubuntu 0.6.1 Beta | Fedora 0.9.0 RC5 |
| --- | --- | --- |
| **MacBookPro13,2** · 13-inch Late 2016 | Full profile. Earlier Ubuntu release physically tested. | Full profile. RC5 upgrade and connected eGPU startup physically tested. |
| **MacBookPro13,3** · 15-inch Late 2016 | Preview. Touch Bar and optional audio trials, plus stock Wi-Fi testing. Hardware-unverified. | Experimental Touch Bar, audio and backlight trials. Stock Wi-Fi. Hardware-unverified. |
| **MacBookPro14,2** · 13-inch Mid 2017 | Preview. Touch Bar and optional audio trials, plus a board-checked Wi-Fi calibration trial. Hardware-unverified. | Experimental Touch Bar, audio and backlight trials, plus board-checked Wi-Fi calibration. Hardware-unverified. |
| **MacBookPro14,3** · 15-inch Mid 2017 | Preview. Touch Bar and optional audio trials, plus stock Wi-Fi testing. Hardware-unverified. | Experimental Touch Bar, audio and backlight trials. Stock Wi-Fi. Hardware-unverified. |

Macs without a T1 chip, including T2 Macs and Apple silicon models, are outside this project’s scope.

## Help and project resources

[Report a problem or share a test result](https://github.com/joshuaypdx/macbook-t1-support/issues/new/choose) · [Ubuntu troubleshooting](docs/TROUBLESHOOTING.md) · [Fedora recovery](https://github.com/joshuaypdx/macbook-t1-support/blob/v0.9.0-rc.5/fedora/RECOVERY.md) · [Separate eGPU project information](docs/EGPU.md)

Include your Mac model identifier, distribution, kernel version and installer version. Redact serial numbers, Wi-Fi MAC addresses and personal information from reports.

[Ubuntu source](src/) · [Fedora RC5 source](https://github.com/joshuaypdx/macbook-t1-support/tree/v0.9.0-rc.5/fedora) · [Contribute](CONTRIBUTING.md) · [Credits and licenses](NOTICE.md) · [Security](SECURITY.md)
