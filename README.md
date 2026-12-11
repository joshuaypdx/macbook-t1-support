# MacBook T1 Support for Fedora

This branch maintains the Fedora Workstation 45 implementation. Its release baseline is **0.9.0 RC5**.

- [Download the Fedora binary RPM](https://github.com/joshuaypdx/macbook-t1-support/releases/download/v0.9.0-rc.5/mbp132-support-0.9.0-0.5.rc5.fc45.noarch.rpm)
- [Release notes, source RPM and SHA-256 checksums](https://github.com/joshuaypdx/macbook-t1-support/releases/tag/v0.9.0-rc.5)
- [Installation and testing](fedora/RC5-TEST.md) · [Recovery](fedora/RECOVERY.md) · [Offline kernel updates](fedora/OFFLINE-UPDATES.md)

## Hardware and validation

The RC4-to-RC5 upgrade and connected eGPU startup passed on MacBookPro13,2. MacBookPro13,3, MacBookPro14,2 and MacBookPro14,3 have experimental profiles. See the [physical acceptance record](fedora/ACCEPTANCE.md) for the scope of testing.

Install from a working Fedora session and run `mbp132-support`. Restart once to try eligible fixes, then choose **Keep this setup** or **Restore original setup**. Keep the stock Fedora recovery entry. The same installation and recovery checks apply across ordinary boot media. Suspend/resume remains under investigation.

## Source

[Fedora implementation](fedora/) · [Exact source shipped with RC5](https://github.com/joshuaypdx/macbook-t1-support/tree/v0.9.0-rc.5/fedora) · [License](fedora/LICENSE) · [Project homepage](https://github.com/joshuaypdx/macbook-t1-support)

[Report a problem or a test result](https://github.com/joshuaypdx/macbook-t1-support/issues/new/choose) · [Contributing](CONTRIBUTING.md) · [Security](SECURITY.md) · [Development roadmap](ROADMAP.md)
