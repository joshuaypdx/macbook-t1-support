# MacBook T1 Support 0.6.1 beta source

This directory contains the Ubuntu implementation. See the [Fedora source guide](../fedora/README.md) for the RPM on this branch.

The Debian package retains the `mbp132-support` package and command name for upgrades. See the [installation guide](../docs/INSTALL.md) and [compatibility table](../docs/COMPATIBILITY.md).

Run `python3 src/tests/test_package.py` from the repository root for offline tests and `python3 tests/verify-release.py` to verify the published package against this source tree.
