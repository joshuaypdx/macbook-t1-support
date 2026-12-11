# 0.9.0 RC5 · Fedora 45

- Verify Fedora's boot and recovery files without requiring USB storage, Btrfs root or a single disk.
- Try eligible hardware fixes independently, discover the matching Wi-Fi interface and prepare one test restart.
- Use installed Fedora kernel metadata and exact build files. Preserve existing T1 profiles and recovery data across upgrades.

# 0.9.0 RC4 · Fedora 45

- Add separate Touch Bar, audio, Wi-Fi and keyboard backlight trials on eligible T1 models using Ubuntu's model and subsystem checks.
- Preserve the selected features across Fedora kernel trials and retain the stock and known-good recovery entries.
- Keep the MacBookPro13,2 full installation and existing startup IDs compatible with RC3.2.

# 0.9.0 RC3.2 · Fedora 45

- Clarify the T1 boot label and retain Fedora's stock kernel, rescue and firmware entries. Limit T1 runtime units to the T1 boot profile and retain the kernel-install hook.

# 0.9.0 RC3.1 · Fedora 45

- Add `mbp132-support tidy-menu` to shorten verified T1 titles and archive eligible obsolete T1 entries while retaining verified boot options.

# 0.9.0 RC3 · Fedora 45

- Guide setup, trial approval, another test boot, diagnostics and rollback through `mbp132-support`.
- Display installed health and test options without reinstallation or repeated approval.
- Stage the running normal Fedora 45 kernel and remember its recovery entry. Preserve RC1 and RC2 anchors and automatic maintenance across RPM upgrades.
- Record the successful RC2 physical 7.3.7 to 7.3.8 migration and the accepted extra reboot after an offline kernel update.
- Maintain RC2 offline consent and safeguards. Leave pinned driver sources, firmware configuration, and module build and verification commands intact.

# 0.9.0 RC2 · Fedora 45

- Detect DNF5 transactions invalidated by a package database change. Offer to discard the stale transaction and its cached downloads only with explicit interactive consent.
- Preserve valid pending updates and stop on ambiguous state or an existing offline boot trigger. Recheck status and file identity immediately before cleanup.
- Cover absent, valid pending, and invalidated transactions in regression tests, including cancellation and replacement while waiting for consent.

# 0.9.0 RC1 · Fedora 45

- Adopt the Ubuntu 0.6.1 command name, opt-in apply, preflight, diagnostics and remove workflow and original license. Ubuntu uses DKMS, APT update monitoring, multiple hardware profiles and a fixed fallback. Fedora keeps Beta 1's narrower USB-only profile, private dracut module overlay, one-shot GRUB trial and explicit keep. Ubuntu repair/protect semantics do not apply to this Fedora build.
- Preserve the pinned codec SRPM recipe, snd_seq inclusion, T1 guard, early driver selection and full initramfs verification. Preserve both Wi-Fi calibration files, per-device MAC, WCC and associated power-save policy. No RF or Bluetooth tuning.
- Package the utility directly as a native binary RPM and SRPM. Support fresh install and adoption of Beta 1. Replace visible release and boot branding while preserving legacy identifiers embedded in already-built images.
- Add exact kernel RPM dependencies, active-install DNF protection, kernel-install rebuild hook, local source cache, post-boot health service, update-check, offline transaction and Secure Boot guards. Limit promotion to a verified running trial with connected Wi-Fi and a stock recovery entry.
- Initialize recorded IDs together before staging, retain the failed-build log, and make partial service cleanup retryable. Each new normal kernel gets its own staged profile. A verified trial is promoted automatically; an unsuccessful trial falls back. There are no firmware flashes or live driver rebinds.
