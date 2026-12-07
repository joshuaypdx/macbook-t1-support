# Release qualification

## Baseline supplied by the owner

Fedora 45 Workstation, MacBookPro13,2, external Samsung T9, kernel 7.3.7-300.fc45.x86_64, eGPU disconnected. Beta 1 matched the three running module build IDs and exposed CS8409/CS42L83 analog playback and capture. Earlier trials confirmed speakers and microphone, Touch Bar, backlights, keyboard, trackpad, Bluetooth, Ethernet and HDMI audio. Beta 1 Wi-Fi reached 262.51/99.71 and 266.31/82.41 Mbps, both with 5 ms latency and smooth Bluetooth mouse operation. These observations belong to the baseline.

## Before a production release

- [ ] From clean stock Fedora install the RPM and apply. Save a report before and after reboot. Confirm the alternate image has the expected fingerprints for apple_ibridge, apple_touchbar and snd_hda_codec_cs8409, explicit snd_seq and WCC, stock storage drivers and correct board calibration.
- [ ] Start muted. Test analog playback at low software volume, microphone capture, headphone jack, HDMI and switching endpoints. Never rebind HDA live.
- [ ] Verify Escape/function row, brightness keys, display and keyboard backlights, trackpad, Bluetooth mouse during Wi-Fi throughput, Ethernet and Wi-Fi after association. Compare throughput and power saving against the baseline.
- [ ] Confirm KEEP, normal reboot, then cold boot. Repeat diagnostics and verify GNOME audio, Wi-Fi and backlights each time. Repeat from an already retained Beta 1 image; record its SHA-256 before and after adoption.
- [ ] Exercise failed build, cancellation, interruption, failed trial boot, stock fallback, repeated install, uninstall and reinstall on the USB drive. Retest with pending DNF offline state.
- [ ] Test a normal kernel update with constrained install-only retention, confirm both recorded boot paths survive, and boot the new stock kernel. Check the unsupported-release refusal and recover the old profile via GRUB. Verify automatic staging with no network, automatic promotion after a successful trial and a second normal boot. Inject an incompatible build and a failed health check and confirm the fallback remains available.
- [ ] Test camera, battery, power and attended suspend/resume. Document Touch ID status. eGPU stays out of scope.
- [ ] Obtain owner sign-off on release and publication. The package is unsigned and intended for private candidate testing.

## Checks completed in the build workspace

| Check | Result |
| --- | --- |
| Native packaging | Fedora 45 RPM 6.1.0 built the binary and source RPM. Shell syntax and update state-machine fixtures are run by the spec. |
| RPM lifecycle | DNF installed the release candidate with exact Fedora kernel packages present. An upgrade from the attached Beta 1 RPM preserved the hashes of simulated retained boot artifacts. DNF and direct RPM erase both refused active state. Clean removal and reinstall worked. |
| Exact kernel builds | Built patched CS8409, iBridge and Touch Bar modules against Fedora-signed 7.3.7 and 7.3.8 kernel development packages. Rebuilt all three for 7.3.8 using the local source cache. BTF was skipped for the Touch Bar modules in the build workspace because vmlinux was unavailable. |
| Image assembly | Fedora dracut built and unpacked the 7.3.8 test image. Verified both calibration files, Broadcom binary firmware and WCC, snd_seq, all three module fingerprints, included stock drivers, and binary module-index selection. The workspace supplied a private copy of the kernel module tree in place of the production mount namespace. |
| Update and recovery | Simulated kernel-install addition, deferred headers and offline transactions, explicit stock selection, compile failure and retry, consumed one-shot, post-boot verification failure and success, pruning, and stock kernel command-line preservation. |

This is an unsigned Fedora 45 release candidate. The build workspace cannot boot the target MacBook or reproduce its EFI, storage, audio, and radio hardware. On-device acceptance remains open, including a normal DNF kernel upgrade and two subsequent boots.
