# MacBook T1 Support for Fedora 45 · 0.9.0 RC1

This private release candidate targets **MacBookPro13,2, kernel 7.3.7-300.fc45.x86_64**. Subsequent normal Fedora 45 x86_64 kernels are rebuilt automatically after the first successful KEEP. Use Fedora Workstation on the external USB disk, with its own Btrfs root, /boot, mounted EFI partition, GRUB environment and BLS entries. Disconnect the eGPU throughout. Other layouts, including internal and encrypted installations, have no qualification. The utility refuses Secure Boot enforcement or an unknown status. It does not enroll keys or change firmware.

## Install or upgrade from Beta 1

1. From the Fedora desktop, check `uname -r`. Confirm it matches the kernel above. Open a terminal in the download folder. Install the local utility with `sudo dnf --setopt=installonly_limit=0 install ./mbp132-support-0.9.0-0.1.rc1.fc45.noarch.rpm`. Review the transaction. If it proposes erasing your recovery kernel or cannot resolve the exact kernel packages, stop. The utility RPM has no driver activation or boot-selection scriptlet. The transaction installs the Fedora build toolchain. If the matching kernel-devel or kernel-devel-matched package has aged out of your mirrors, obtain the Fedora-signed RPM for your exact installed kernel from Fedora Koji. Inspect its signature with rpmkeys --checksig and install that prerequisite before proceeding.
2. Run **`mbp132-support install`** from your normal desktop account. It requests sudo, checks the machine and boot layout, then asks before acquiring build prerequisites and three pinned sources. Keep AC power connected. The alternate initramfs is verified before a single trial is armed. Answer the reboot prompt when ready. If you decline, the trial remains scheduled for your next reboot.
3. In the trial, connect to Wi-Fi. Run **`mbp132-support status`**. Expect three matching running fingerprints. Test the Touch Bar including Esc, both backlights, Wi-Fi with your Bluetooth mouse, speakers and microphone. Use GNOME Sound through PipeWire. Start muted and raise software volume only slightly. Raw ALSA hw/plughw bypasses volume control. No safe maximum has been established. Avoid live HDA unload or rebind.
4. Run **`mbp132-support keep`** from the working trial. It checks the three running build IDs, Broadcom binding, WCC, connected Wi-Fi power saving, firmware path and stock recovery files before prompting for KEEP. KEEP also caches the pinned sources once and enables the update timer. Reboot normally and check again. Select the stock entry at any point to recover.

Already booted into a working Beta 1 trial? Steps 1 and 2 recognize it and offer to keep the existing image without rebuilding the drivers. Its old GRUB title is replaced when you confirm KEEP. Private service names, firmware directory, kernel marker and state paths retain their tested names so existing images still resolve their dependencies.

## Kernel updates

When Fedora has no persistent kernel command-line file, KEEP copies the verified stock BLS options into /etc/kernel/cmdline. This prevents Fedora from copying trial-only flags from the running system into future stock entries. Rollback removes that file only if the utility created it and its contents still match.

The first confirmed 7.3.7 image is a permanent recovery anchor while this RPM is installed. Exact RPM dependencies retain its kernel-core, kernel-modules-core, kernel-modules and kernel-modules-extra. DNF also protects the active support utility. Ordinary updates can install newer kernels alongside it. Review free space in /boot. If DNF proposes pruning the anchor, use `sudo dnf --setopt=installonly_limit=0 upgrade` for that transaction after checking space. Avoid forced erasure and manual deletion of kernel files.

On a normal kernel addition, Fedora first builds its stock image and BLS entry. The support hook then restores the verified fallback if Fedora selected that new stock entry. It checks the exact kernel-devel, builds the codec via akmodsbuild and both T1 modules via Kbuild, and generates an additional dracut image. Rebuilds use the pinned local sources and byte-compare the retained per-device Wi-Fi calibration. They leave the stock image, installed modules and shared firmware unchanged.

Only a candidate that passes the ABI, dependency-index and unpacked-image checks is armed for a single boot. The service checks the loaded module fingerprints, ALSA endpoints, connected Wi-Fi with power saving off, WCC and the firmware path after boot. On success it retains that kernel automatically. Until Wi-Fi associates and verification succeeds, the previous selection remains the default for the following boot. The first hardware-tested kernel remains available even after later kernel pruning.

A failed build leaves a log and the fallback selection. A failed boot consumes the one-shot and the service does not rearm it in a loop. A timer checks again every five minutes for delayed headers, pending offline transactions and startup health. An offline update can therefore boot the previous working profile once and stage the candidate for the following normal reboot. The utility never restarts the machine for an update. No manual driver reinstallation is part of this process.

Use `mbp132-support update-check` to see per-kernel status and GRUB selections. For detailed diagnostics use `sudo journalctl -u mbp132-updates.service`. After resolving a reported build or boot failure, `mbp132-support update-retry` explicitly retries the latest candidate from the known-good entry. Other architectures, debug kernels and other Fedora releases are outside this profile. A compile success alone does not qualify a new kernel for production.

## Commands

| Command | Purpose |
| --- | --- |
| mbp132-support | Guided menu |
| mbp132-support preflight | Check model, OS, disk, boot policy and running kernel |
| mbp132-support install | Stage a one-shot trial, or verify and keep a running trial |
| mbp132-support prepare | Stage without arming |
| mbp132-support retry | Arm a completed trial once with verbose boot |
| mbp132-support status | Save diagnostics to mbp132-support-report.txt in your home directory |
| mbp132-support update-check | Show installed kernels, candidate state, timer and boot selections |
| mbp132-support update-retry | Retry a failed latest update from a working fallback |
| mbp132-support keep | Confirm the tested image as default |
| mbp132-support remove | Roll back from stock Fedora. Aliases include uninstall and rollback. |

## Maintainers

Build in Fedora 45 with rpm-build and redhat-rpm-config installed. Run `rpmbuild -ta mbp132-support-0.9.0.tar.gz` to create both packages under ~/rpmbuild. The SRPM can also be rebuilt with rpmbuild --rebuild. Packaging needs neither the laptop nor a prior release. Driver compilation at apply time needs the exact kernel-devel and internet access. Do not substitute another build if a pinned prerequisite is unavailable.

See RECOVERY.md for rollback, ACCEPTANCE.md for the qualification record and remaining gates, NOTICE.md for provenance, and CHANGELOG.md for the Ubuntu comparison.
