# MacBook T1 Support

Restore Touch Bar, internal audio and Broadcom Wi-Fi features on supported 2016–2017 Intel MacBook Pro models with Apple’s T1 chip. Choose the package for your Linux distribution and check your model below. Both releases are public pre-releases.

## Ubuntu 26.04 LTS · 0.6.1 Beta

**[Download the DEB installer](https://github.com/joshuaypdx/macbook-t1-support/releases/download/v0.6.1-beta.1/mbp132-support_0.6.1_all.deb)** · [Release notes and checksums](https://github.com/joshuaypdx/macbook-t1-support/releases/tag/v0.6.1-beta.1)

Install the DEB, run `sudo mbp132-support preflight`, then follow the installation guide for your model. The full profile was physically tested on MacBookPro13,2 with Ubuntu 26.04.1 and T1 Support 0.5.0. The 0.6.1 Beta has offline verification and still awaits physical testing.

[Install or roll back](docs/INSTALL.md) · [Compatibility](docs/COMPATIBILITY.md#ubuntu-2604-lts--061-beta) · [Known issues](docs/KNOWN_ISSUES.md) · [Kernel updates](docs/UPDATES.md)

## Fedora Workstation 45 · 0.9.0 RC5

**[Download the binary RPM](https://github.com/joshuaypdx/macbook-t1-support/releases/download/v0.9.0-rc.5/mbp132-support-0.9.0-0.5.rc5.fc45.noarch.rpm)** · [Source RPM, release notes and checksums](https://github.com/joshuaypdx/macbook-t1-support/releases/tag/v0.9.0-rc.5)

Install the RPM and run `mbp132-support`. Restart once to try eligible features, then choose **Keep this setup** or **Restore original setup**. The RC4-to-RC5 upgrade and connected eGPU startup passed on MacBookPro13,2.

[Installation and testing](fedora/RC5-TEST.md) · [Compatibility](docs/COMPATIBILITY.md#fedora-workstation-45--090-rc5) · [Acceptance record](fedora/ACCEPTANCE.md) · [Recovery](fedora/RECOVERY.md) · [RC3.2 recovery release](https://github.com/joshuaypdx/macbook-t1-support/releases/tag/v0.9.0-rc.3.2)

> [!WARNING]
> **Fedora T1 + eGPU suspend advisory.** Kernel panics were reported after suspected suspend on a combined setup. The cause remains unconfirmed. Pending investigation, disable **Automatic Suspend** in **Settings → Power** for both battery and plugged-in use. [GNOME power settings help](https://help.gnome.org/gnome-help/power-autosuspend.html)

## MacBook compatibility

| Model | Ubuntu 0.6.1 Beta | Fedora 0.9.0 RC5 |
| --- | --- | --- |
| **MacBookPro13,2** · 13-inch Late 2016 | Full profile. Earlier Ubuntu package physically tested. | Full profile. RC5 upgrade and connected eGPU startup physically tested. |
| **MacBookPro13,3** · 15-inch Late 2016 | Experimental. Touch Bar, optional audio and keyboard backlight trials, and stock Wi-Fi. | Experimental. Touch Bar, optional audio and keyboard backlight trials, and stock Wi-Fi. |
| **MacBookPro14,2** · 13-inch Mid 2017 | Experimental. Touch Bar, optional audio and keyboard backlight trials, plus board-checked Wi-Fi calibration. | Experimental. Touch Bar, optional audio and keyboard backlight trials, plus board-checked Wi-Fi calibration. |
| **MacBookPro14,3** · 15-inch Mid 2017 | Experimental. Touch Bar, optional audio and keyboard backlight trials, and stock Wi-Fi. | Experimental. Touch Bar, optional audio and keyboard backlight trials, and stock Wi-Fi. |

The experimental profiles await project hardware validation. Try Wi-Fi calibration only if stock Wi-Fi fails and your board matches. See the [full compatibility guide](docs/COMPATIBILITY.md) for feature checks and current physical test coverage. Eligibility is limited to the listed Intel T1 MacBook Pro models. The same installation and recovery guidance applies to internal SSDs, external SSDs and USB flash drives.

## Help and project resources

When reporting a problem, include your Mac model identifier, distribution, kernel version and package version. Redact serial numbers, Wi-Fi MAC addresses and personal information.

[Report a problem or share a test result](https://github.com/joshuaypdx/macbook-t1-support/issues/new/choose) · [Ubuntu troubleshooting](docs/TROUBLESHOOTING.md) · [Separate eGPU project](docs/EGPU.md)

[Ubuntu source](src/) · [Fedora source](fedora/) · [Contribute](CONTRIBUTING.md) · [Credits and licenses](NOTICE.md) · [Security](SECURITY.md)
