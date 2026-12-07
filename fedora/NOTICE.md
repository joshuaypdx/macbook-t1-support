# Source and license record

Integration and documentation carry the original MIT license from joshuaypdx/macbook-t1-support, tag v0.6.1-beta.1, commit b87dc41632fe17888f0aaf1977b753a2ab1c0aa5. LICENSE is the unchanged upstream file. These packages contain the integration utility, packaging and documentation. Driver source, compiled drivers, Apple firmware and Wi-Fi calibration are fetched or used locally and are excluded from the distributable artifacts.

| Retrieved component | Exact repository revision | Use and license notes |
| --- | --- | --- |
| Fedora CS8409 kit | https://github.com/rcarmo/fedora-silverblue-macbook/tree/0c1f9783b6e38f4fcce5d250b0fb0fce5f7557cd | Fedora 45 embedded SRPM version 0.1.20261205. Its packaging/sources/macbook-cs8409-0.1.20261205/LICENSE contains GPL v2. Preserve upstream notices. |
| iBridge and Touch Bar | https://github.com/AJ-dev-i60/t1-touchbar/tree/20d65c7b0fe6d05ea9734f869b27384a62de5109 | The pinned C files declare SPDX GPL-2.0 and MODULE_LICENSE GPL. The repository-level LICENSE is MIT. Driver built locally with its own kernel build flags. |
| BCM43602 board calibration | https://github.com/DeyAgrO/macbook-pro-13-2-linux/tree/c005707321186f6ac6ac81fbe577226189568f69 | The pinned repository includes an MIT license. The calibration file has no separate attribution; it is used with per-device MAC handling. Redistribution and RF provenance have not been established. Do not include the generated calibration or host initramfs in releases. |

Speaker restrictions come from the pinned audio repository, especially audio/audio-upstream.md and docs/KNOWN-ISSUES.md. Direct ALSA output has no hardware volume protection. For update mechanism references see https://packages.fedoraproject.org/pkgs/akmods/akmods/ and https://www.freedesktop.org/software/systemd/man/latest/kernel-install.html. This community integration is independent of Fedora, Apple, Broadcom and the driver authors.
