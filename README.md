# MacBook T1 Support for Fedora · 0.9.0 RC5

![Status: Public pre-release](https://img.shields.io/badge/status-Public%20pre--release-orange) ![Fedora Workstation 45](https://img.shields.io/badge/Fedora%20Workstation-45-294172) ![Hardware tested on MacBookPro13,2](https://img.shields.io/badge/tested-MacBookPro13%2C2-2472A3)

MacBook T1 Support helps restore the Touch Bar, internal audio, Wi-Fi and backlight controls on older Intel MacBook Pros running Fedora Workstation 45. This release verifies Fedora boot and recovery without requiring USB storage, Btrfs for the root filesystem or a shared physical disk.

[Download the RC5 RPM](https://github.com/joshuaypdx/macbook-t1-support/releases/download/v0.9.0-rc.5/mbp132-support-0.9.0-0.5.rc5.fc45.noarch.rpm) · [Release notes and checksums](https://github.com/joshuaypdx/macbook-t1-support/releases/tag/v0.9.0-rc.5)

[Installation and testing](fedora/RC5-TEST.md) · [Compatibility](docs/COMPATIBILITY.md) · [Recovery](fedora/RECOVERY.md) · [Known issues](docs/KNOWN_ISSUES.md) · [Release notes](docs/RELEASE_NOTES.md)

## Hardware and validation

MacBookPro13,2 has the full profile. MacBookPro13,3, MacBookPro14,2 and MacBookPro14,3 have experimental per-feature profiles. The RC4-to-RC5 upgrade and connected eGPU startup passed on MacBookPro13,2. Fresh hardware installation, recovery boot, subsequent kernel migration and the three experimental model profiles were outside that run. See the [acceptance record](fedora/ACCEPTANCE.md) for the details.

## Source and support

[Original RC5 source snapshot](https://github.com/joshuaypdx/macbook-t1-support/tree/21f8841e6123c4316fcc3a23a818e43e917f92c3/fedora) · [Fedora source guide](fedora/README.md) · [Attribution](fedora/NOTICE.md) · [Report an issue](https://github.com/joshuaypdx/macbook-t1-support/issues/new/choose) · [Project homepage](https://github.com/joshuaypdx/macbook-t1-support)
