# MacBook T1 Support for Fedora · 0.9.0 RC3.1

![Status: Development snapshot](https://img.shields.io/badge/status-Development%20snapshot-orange) ![Fedora Workstation 45](https://img.shields.io/badge/Fedora%20Workstation-45-294172) ![Hardware tested on MacBookPro13,2](https://img.shields.io/badge/tested-MacBookPro13%2C2-2472A3)

MacBook T1 Support helps restore the Touch Bar, internal audio, Wi-Fi and backlight controls on older Intel MacBook Pros running Fedora Workstation 45. This RC3 maintenance build keeps existing T1 profiles and adds a command to tidy their boot entries.

The expected RPM is `mbp132-support-0.9.0-0.3.rc3.2.fc45.noarch.rpm`. There is no public release download for this candidate.

[Installation and testing](fedora/README.md) · [Compatibility](docs/COMPATIBILITY.md) · [Recovery](fedora/RECOVERY.md) · [Known issues](docs/KNOWN_ISSUES.md) · [Release notes](docs/RELEASE_NOTES.md)

## Hardware and validation

The installer targets MacBookPro13,2. The owner reported a successful RPM upgrade and menu maintenance during the paired T1 RC3.1 and eGPU Alpha 6.2 trial. Those checks did not cover a fresh installation or a new kernel migration. See the [acceptance record](fedora/ACCEPTANCE.md) for the details.

## Source and support

[Original RC3.1 source snapshot](https://github.com/joshuaypdx/macbook-t1-support/tree/3b63b40a6a0acf264b1fda7f1e9cb936f14d6fde/fedora) · [Fedora source guide](fedora/README.md) · [Attribution](fedora/NOTICE.md) · [Report an issue](https://github.com/joshuaypdx/macbook-t1-support/issues/new/choose) · [Project homepage](https://github.com/joshuaypdx/macbook-t1-support)
