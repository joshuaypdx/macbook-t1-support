# MacBook T1 Support for Fedora · 0.9.0 RC3.2

![Status: Public pre-release](https://img.shields.io/badge/status-Public%20pre--release-orange) ![Fedora Workstation 45](https://img.shields.io/badge/Fedora%20Workstation-45-294172) ![Hardware tested on MacBookPro13,2](https://img.shields.io/badge/tested-MacBookPro13%2C2-2472A3)

MacBook T1 Support helps restore the Touch Bar, internal audio, Wi-Fi and backlight controls on older Intel MacBook Pros running Fedora Workstation 45. This maintenance release clarifies the T1 and stock Fedora boot choices and coordinates their labels with the independent eGPU project.

[Download the RC3.2 RPM](https://github.com/joshuaypdx/macbook-t1-support/releases/download/v0.9.0-rc.3.2/mbp132-support-0.9.0-0.3.rc3.3.fc45.noarch.rpm) · [Release notes and checksums](https://github.com/joshuaypdx/macbook-t1-support/releases/tag/v0.9.0-rc.3.2)

[Installation and testing](fedora/README.md) · [Compatibility](docs/COMPATIBILITY.md) · [Recovery](fedora/RECOVERY.md) · [Known issues](docs/KNOWN_ISSUES.md) · [Release notes](docs/RELEASE_NOTES.md)

## Hardware and validation

The installer targets MacBookPro13,2. The RPM upgrade, boot labels, configured default and connected eGPU startup passed on MacBookPro13,2. Stock Fedora startup, disconnected startup and recovery through the proposed submenu were deferred. See the [acceptance record](fedora/ACCEPTANCE.md) for the details.

## Source and support

[Original RC3.2 source snapshot](https://github.com/joshuaypdx/macbook-t1-support/tree/f98331ecc2938e0200ebd391a9035528c81f01e6/fedora) · [Fedora source guide](fedora/README.md) · [Attribution](fedora/NOTICE.md) · [Report an issue](https://github.com/joshuaypdx/macbook-t1-support/issues/new/choose) · [Project homepage](https://github.com/joshuaypdx/macbook-t1-support)
