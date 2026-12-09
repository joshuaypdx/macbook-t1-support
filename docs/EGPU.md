# Optional external graphics on Linux

[MacBook eGPU Support for Linux](https://github.com/joshuaypdx/macbook-egpu-support) has its own installer, source and recovery documentation. The `mbp132-support` package focuses on the Touch Bar, audio and Wi-Fi. eGPU Support can be installed and removed separately.

- [Fedora Workstation 45 · Alpha 6.3 experimental pre-release](https://github.com/joshuaypdx/macbook-egpu-support/releases/tag/v0.1.0-alpha6.3)
- [Ubuntu 26.04.1 LTS · 0.9.3 RC1 experimental pre-release](https://github.com/joshuaypdx/macbook-egpu-support/releases/tag/v0.9.3-rc.1)

The reference setup is a **MacBookPro13,2** with a **Razer Core X Chroma** and a **Radeon RX 6800 XT**. The eGPU project uses an Apple EFI helper and a targeted PCIe memory-resource repair. Read its hardware and recovery requirements before running the trial. Hotplug, live removal and suspend/resume are unverified. For combined Fedora T1/eGPU systems, disable automatic suspend while the reported kernel panics are investigated.
