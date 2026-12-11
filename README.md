# MacBook T1 Support for Ubuntu

This branch maintains the Ubuntu 26.04 LTS implementation. Its release baseline is **0.6.1 Beta**.

- [Download the Ubuntu DEB](https://github.com/joshuaypdx/macbook-t1-support/releases/download/v0.6.1-beta.1/mbp132-support_0.6.1_all.deb)
- [Release notes and SHA-256 checksum](https://github.com/joshuaypdx/macbook-t1-support/releases/tag/v0.6.1-beta.1)
- [Installation, testing and recovery](docs/ubuntu.md) · [Compatibility](docs/COMPATIBILITY.md) · [Kernel updates](docs/UPDATES.md)

## Hardware and validation

MacBookPro13,2 has the full profile. The earlier 0.5.0 package passed physical testing on that model. The 0.6.1 Beta has offline verification and still awaits project hardware testing. MacBookPro13,3, MacBookPro14,2 and MacBookPro14,3 have experimental options. For the experimental profiles, Wi-Fi calibration is available only on a matching MacBookPro14,2 board after stock Wi-Fi fails.

Start from a working Ubuntu installation, keep a recovery entry, and run the read-only preflight before setup. Follow the guide for the confirmation phrase appropriate to your model.

## Source

[Ubuntu implementation](src/) · [Exact source shipped with 0.6.1 Beta](https://github.com/joshuaypdx/macbook-t1-support/tree/v0.6.1-beta.1/src) · [License](LICENSE) · [Project homepage](https://github.com/joshuaypdx/macbook-t1-support)

[Report a problem or a test result](https://github.com/joshuaypdx/macbook-t1-support/issues/new/choose) · [Contributing](CONTRIBUTING.md) · [Security](SECURITY.md) · [Development roadmap](ROADMAP.md)
