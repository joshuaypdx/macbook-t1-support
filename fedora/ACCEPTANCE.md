# Release qualification

## RC5 physical acceptance · December 10, 2026

**Passed on MacBookPro13,2.** The owner upgraded an existing permanent installation from RC4 to RC5 on Fedora Workstation 45 with eGPU Beta 1 installed independently. The guided installer recognized the existing setup. Hardware checks passed before and after a normal restart. Kernel `7.3.8-300.fc45.x86_64` stayed active, `7.3.7-300.fc45.x86_64` remained available for recovery, and automatic T1 kernel maintenance remained configured. With the enclosure connected, both graphics drivers were active and eGPU automatic maintenance stayed enabled.

The accepted binary is `mbp132-support-0.9.0-0.5.rc5.fc45.noarch.rpm`. The tested source tree is `86cc9d0ca7e01610deec7d7b0059bfe806f95ff4`. The RPMs and checksums are preserved for independent review.

Fresh hardware installation, an actual recovery boot, subsequent kernel migration and the other T1 model profiles were outside this run. The internal-SSD VM results below are sufficient for RC5 publication review of the standard internal storage path. Physical internal-SSD testing is optional. The observed configuration records the scope of this run. Storage transport and root filesystem are not eligibility requirements.

**Next priority after RC5 publication.** Reuse existing crash diagnostics to investigate the kernel panic observed after suspected suspend on the combined Fedora T1 and eGPU setup. Verify whether suspend or resume was involved, then compare stock Fedora, T1 only, eGPU only and the combined setup on the same kernel. Vary boot storage separately if the evidence points to it. Establish where the failure starts before proposing a change, keeping the known-good startup and recovery paths available and both products independent.

## RC5 automated verification

The automated suite covers feature discovery, locked boot selection, preservation of existing profiles, offline-update handling, and trial promotion and recovery. The internal-SSD boot test used QEMU/OVMF, Fedora GRUB/BLS and a Fedora kernel on disposable GPT/NVMe virtual disks. Btrfs and ext4 roots passed with a separate ext4 boot partition and Fedora EFI files on FAT. The trial used the staged entry once, cleared the one-time selection and preserved the stock default. An unaccepted trial returned to stock on the next boot.

The VM exercised the Fedora boot path without Apple hardware or its patched drivers. See the [RC5 test guide](RC5-TEST.md) for setup and recovery instructions.

## RC4 physical acceptance · December 9, 2026

**Passed on MacBookPro13,2.** The owner upgraded an existing permanent Fedora Workstation 45 installation to RC4. The permanent hardware profile, retained recovery kernel and automatic maintenance configuration were preserved. Running hardware checks passed after connecting Wi-Fi. After a normal restart with the enclosure connected, the separately installed eGPU test build initialized both graphics drivers successfully, and both automatic maintenance timers reported active.

**Known usability issue.** The permanent-installation health check reports an error when Ethernet is connected and Wi-Fi is unassociated. Connect to Wi-Fi and rerun the health check. A future improvement should report Wi-Fi association separately from working wired connectivity.

**Outstanding physical validation.** MacBookPro13,3, MacBookPro14,2 and MacBookPro14,3 remain experimental. Fresh installation, recovery boot and rollback, a subsequent kernel migration, and suspend/resume remain open for RC4. Recovery kernel retention and active maintenance timers were observed during the upgrade test. Actual recovery and migration are separate acceptance checks.

RC3.2 remains the known-good recovery release. See [the RC4 installation and acceptance guide](RC4-TEST.md).

## RC3.2 physical acceptance · December 8, 2026

The owner verified the RPM checksum and upgraded successfully. The coordinated T1 and eGPU setup showed the intended GRUB labels and selected the configured default automatically. The connected eGPU startup also passed. The previous known-good T1 kernel was booted successfully on an earlier baseline and was not retested here.

Stock Fedora startup, disconnected startup and the new recovery submenu were deferred by the owner. The acceptance is sufficient for the RC3.2 public pre-release.

See [Fedora boot menu design and operation](BOOT-MENU-GUIDE.md) for the testing visibility policy, Left Shift behavior and rollback steps.

## RC3 physical upgrade acceptance · December 6, 2026

**Passed.** The owner upgraded a permanent RC2 installation to RC3 on a MacBookPro13,2 running Fedora Workstation 45. The unified installer recognized the existing permanent installation. Hardware checks passed. A normal reboot retained kernel `7.3.8-300.fc45.x86_64`, with automatic maintenance and recovery retention configured.

**Known usability issue.** The first installer launch coincided with the maintenance lock and immediately exited with an error. Retrying succeeded. A future release should explain that maintenance is in progress and offer a bounded wait or a clear retry prompt.

**Outstanding physical tests.** Fresh installation on stock Fedora and an actual recovery boot into the retained kernel still need verification. Failed-trial rollback and the post-recovery return to the preferred kernel also remain open. RC3 is a public pre-release for testing. Production sign-off remains pending.

The additional normal restart after a Fedora offline kernel update remains an accepted limitation.

## Baseline supplied by the owner

Fedora 45 Workstation, MacBookPro13,2, external Samsung T9, kernel 7.3.7-300.fc45.x86_64, eGPU disconnected. Beta 1 matched the three running module build IDs and exposed CS8409/CS42L83 analog playback and capture. Earlier trials confirmed speakers and microphone, Touch Bar, backlights, keyboard, trackpad, Bluetooth, Ethernet and HDMI audio. Beta 1 Wi-Fi reached 262.51/99.71 and 266.31/82.41 Mbps, both with 5 ms latency and smooth Bluetooth mouse operation. These observations belong to the baseline.

## RC2 physical kernel migration · December 6, 2026

**Passed on the owner's MacBookPro13,2 with Fedora Workstation 45.** A normal GNOME Software Restart & Update moved the active MacBook profile from `7.3.7-300.fc45.x86_64` to `7.3.8-300.fc45.x86_64`. Fedora's offline update was followed by one additional normal reboot. The update worker rebuilt the patched drivers without manual reinstallation and then promoted the verified 7.3.8 entry to the permanent GRUB default. The 7.3.7 kernel remained installed as the recovery anchor.

| Check | Physical RC2 result |
| --- | --- |
| Runtime fingerprints | `apple_ibridge`, `apple_touchbar` and `snd_hda_codec_cs8409` all reported MATCH. |
| Audio | Audio playback and microphone worked. The diagnostic report listed the CS8409/CS42L83 analog playback and capture endpoints. |
| Input and backlights | Touch Bar, display brightness and keyboard backlight worked. |
| Wi-Fi | Association and connectivity worked. The expected firmware search path and active Wi-Fi service were present. Power saving was off. |
| Promotion and recovery anchor | `update-check` showed 7.3.8 as kept, the maintenance timer enabled and the saved boot entry set to the 7.3.8 MacBook profile. It listed the retained 7.3.7 recovery kernel. |

This verifies the RC2 migration on the owner's hardware. An actual boot back into 7.3.7 for recovery remains outstanding.

## Before a production release

- [ ] From clean stock Fedora install the RPM and apply. Save a report before and after reboot. Confirm the alternate image has the expected fingerprints for apple_ibridge, apple_touchbar and snd_hda_codec_cs8409, explicit snd_seq and WCC, stock storage drivers and correct board calibration.
- [ ] Start muted. Test analog playback at low software volume, microphone capture, headphone jack, HDMI and switching endpoints. Never rebind HDA live.
- [ ] Verify Escape/function row, brightness keys, display and keyboard backlights, trackpad, Bluetooth mouse during Wi-Fi throughput, Ethernet and Wi-Fi after association. Compare throughput and power saving against the baseline.
- [ ] Confirm KEEP, normal reboot, then cold boot. Repeat diagnostics and verify GNOME audio, Wi-Fi and backlights each time. Repeat from an already retained Beta 1 image; record its SHA-256 before and after adoption.
- [ ] Exercise failed build, cancellation, interruption, failed trial boot, stock fallback, repeated install, uninstall and reinstall on the USB drive. Retest with pending DNF offline state.
- [ ] Test a normal kernel update with constrained install-only retention, confirm both recorded boot paths survive, and boot the new stock kernel. Check the unsupported-release refusal and recover the old profile via GRUB. Verify automatic staging with no network, automatic promotion after a successful trial and a second normal boot. Inject an incompatible build and a failed health check and confirm the fallback remains available.
- [ ] Test camera, battery, power and attended suspend/resume. Document Touch ID status. eGPU stays out of scope.
- [ ] Obtain owner sign-off on release and publication. The package is unsigned and intended for pre-release testing.

## Checks completed in the build workspace

| Check | Result |
| --- | --- |
| Native packaging | Fedora 45 RPM 6.1.0 built the binary and source RPM. Shell syntax and update state-machine fixtures are run by the spec. |
| RPM lifecycle | DNF installed the release candidate with exact Fedora kernel packages present. An upgrade from the attached Beta 1 RPM preserved the hashes of simulated retained boot artifacts. DNF and direct RPM erase both refused active state. Clean removal and reinstall worked. |
| Exact kernel builds | Built patched CS8409, iBridge and Touch Bar modules against Fedora-signed 7.3.7 and 7.3.8 kernel development packages. Rebuilt all three for 7.3.8 using the local source cache. BTF was skipped for the Touch Bar modules in the build workspace because vmlinux was unavailable. |
| Image assembly | Fedora dracut built and unpacked the 7.3.8 test image. Verified both calibration files, Broadcom binary firmware and WCC, snd_seq, all three module fingerprints, included stock drivers, and binary module-index selection. The workspace supplied a private copy of the kernel module tree in place of the production mount namespace. |
| Update and recovery | Simulated kernel-install addition, deferred headers and offline transactions, explicit stock selection, compile failure and retry, consumed one-shot, post-boot verification failure and success, pruning, and stock kernel command-line preservation. |

This is an unsigned Fedora 45 release candidate. The build workspace cannot boot the target MacBook or reproduce its EFI, storage, audio, and radio hardware. The owner-reported RC2 migration and RC3 upgrade results are recorded above.


## RC2 offline transaction fix

The owner reproduced the RC1 failure after DNF invalidated an offline
transaction prepared in GNOME Software. Clearing the stale transaction
manually allowed KEEP to complete. RC2 covers the three offline states,
declined consent, a replacement transaction, a boot trigger, and unattended
operation in regression tests. Driver and firmware configuration is unchanged.

In the Fedora 45 build workspace, DNF5 5.4.6.0 prepared an offline
transaction and invalidated it when upgrading RC1 to RC2. The installed
RC2 guard preserved it when consent was declined, cleared it after
explicit consent, allowed the empty state, and left a newly prepared
valid transaction intact. The RC2 kernel migration was subsequently verified on the physical MacBook, as recorded above. The invalidated-transaction consent branch was tested in the build workspace.


## RC3 automated checks and outstanding physical tests

The Fedora 45 updates repository offered 7.3.8-300.fc45.x86_64 when
this candidate was prepared. The RC2 7.3.7 and 7.3.8 driver build results
remain applicable to the unchanged build path. RC3 adds interactive terminal tests for installer state transitions and the
existing offline safety regression suite.

On the physical MacBook, start from updated stock Fedora and verify a
fresh 7.3.8 trial with no 7.3.7 dependency. Exercise Yes, No and More
testing, then confirm reset to stock, retry after an abandoned trial,
and the removal menu on a permanent installation. Exercise a normal Fedora
kernel update from RC3, a failed build, and recovery to the retained kernel.
The RC2-to-RC3 adoption and normal reboot passed as recorded above.


The Fedora 45 build workspace passed 24 automated tests. DNF upgraded
an RC2 RPM with a confirmed-installation fixture and preserved its
boot artifacts, records and timer enablement. DNF reported installonly_limit=0 after migration. A separate DNF install resolved RC3 with only
7.3.8 kernel packages present in the build root's RPM database. These
package tests did not boot a MacBook.
