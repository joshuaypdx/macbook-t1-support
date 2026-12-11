# Security policy

Fedora RC3.2 is a community release candidate. It builds kernel drivers locally and runs integration code as root. The RPM and trial modules are unsigned.

For private security reports, **do not open a public issue containing an exploit or secrets**. Use GitHub's **Report a vulnerability** feature if it is available on the repository's Security tab. Keep sensitive findings and logs out of public issues.

The installer checks exact Git commits for upstream downloads, but third-party dependencies, Wi-Fi calibration data and future kernel compatibility require ongoing review. No automatic update to a new installer is deployed to users.
