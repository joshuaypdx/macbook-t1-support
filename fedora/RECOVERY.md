# Recover or remove Fedora MacBook T1 Support

Run **`mbp132-support`** from Terminal. This opens the available recovery controls for the current boot.

- **The trial boot failed.** Restart. The normal stock entry remains GRUB's default during initial testing. If needed, select the stock Fedora entry manually from GRUB. Choose retry, diagnostics, or removal from the installer. Safe preparation failures can be retried. When staging files remain, use removal before trying again.
- **The trial booted but the hardware did not work.** Choose **No**. This schedules the recorded stock Fedora entry and offers a restart. Once stock Fedora is running, open the installer again to finish cleanup. The same two-boot process applies if you request removal from an installed MacBook profile. From stock Fedora, removal can finish immediately.
- **A future kernel upgrade failed.** Choose a known-good MacBook profile in GRUB. If automatic checks succeed on a candidate, it becomes the default. For unresolved candidate failures, see `mbp132-support update-check` and the acceptance record. The advanced command `mbp132-support update-retry` can retry a failed update from a verified profile.
- **An offline update blocks setup.** A valid transaction is preserved. Complete it in stock Fedora. If DNF5 confirms invalidation and there is no boot trigger, RC3 offers to delete the invalid transaction and cached downloads. Decline to preserve them. For unclear state or an active trigger, inspect `dnf5 offline status` and GNOME Software.
- **The installer says a boot entry or kernel cannot be verified.** Preserve existing boot files. Use stock Fedora from GRUB and collect diagnostics. The installer avoids overwriting an unrelated scheduled boot entry.

After removing hardware support, you can uninstall the utility in your package manager. Build dependencies remain installed. Keep the recorded recovery kernel, other verified MacBook profiles and their stock counterparts while support is installed. The managed DNF5 setting retains them during normal updates. If /boot runs low, review old kernels individually before removing any.

### Undo RC3.1 menu maintenance

The tidy command archives BLS entries by renaming .conf to .conf.disabled in /boot/loader/entries. To restore an archived entry for diagnosis, rename that exact file back if its original name is free. The boot image, kernel and installer state stay in place. A package downgrade to the validated RC3 RPM preserves the active profile and maintenance configuration. The shorter menu titles can be left in place.

### Downgrade RC3.2

Keep your saved and retained boot entries. Use the verified RC3.1 RPM with sudo rpm -U --oldpackage --nopre ./mbp132-support-0.9.0-0.3.rc3.2.fc45.noarch.rpm. The older RPM's pre-install allowlist predates RC3.2. This command skips only that pre-install script. Reboot and verify the saved boot and maintenance timer.
