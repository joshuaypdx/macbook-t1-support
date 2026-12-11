# Recover or remove Fedora MacBook T1 Support

Run **`mbp132-support`** from Terminal. This opens the available recovery controls for the current boot.

- **The trial boot failed.** Restart. The normal stock entry remains GRUB's default during initial testing. If needed, select the stock Fedora entry manually from GRUB. Choose retry, diagnostics, or removal from the installer. Safe preparation failures can be retried. When staging files remain, use removal before trying again.
- **The trial booted but the hardware did not work.** Choose **Restore original setup**. This schedules the recorded stock Fedora entry and offers a restart. Once stock Fedora is running, open the installer again to finish cleanup. The same process applies if you request removal from an installed MacBook profile. From stock Fedora, removal can finish immediately.
- **A future kernel upgrade failed.** Choose a known-good MacBook profile in GRUB. If automatic checks succeed on a candidate, it becomes the default. For unresolved candidate failures, see `mbp132-support update-check` and the acceptance record. The advanced command `mbp132-support update-retry` can retry a failed update from a verified profile.
- **An offline update blocks setup.** A valid transaction is preserved. Complete it in stock Fedora. If DNF5 confirms invalidation and there is no boot trigger, the installer offers to delete the invalid transaction and cached downloads. Decline to preserve them. For unclear state or an active trigger, inspect `dnf5 offline status` and GNOME Software.
- **The installer says a boot entry or kernel cannot be verified.** Preserve existing boot files. Use stock Fedora from GRUB and collect diagnostics. The installer avoids overwriting an unrelated scheduled boot entry.

After removing hardware support, you can uninstall the utility in your package manager. Build dependencies remain installed. Keep the recorded recovery kernel, other verified MacBook profiles and their stock counterparts while support is installed. The managed DNF5 setting retains them during normal updates. If /boot runs low, review old kernels individually before removing any.

### Restore an archived boot entry

The menu maintenance command archives BLS entries by renaming `.conf` to `.conf.disabled` in `/boot/loader/entries`. To restore an archived entry for diagnosis, rename that exact file back if its original name is free. The boot image, kernel and installer state stay in place.

### Earlier releases

Use the instructions attached to the installed version when recovering an older deployment. Keep the saved and retained boot entries. [RC3.2 recovery release](https://github.com/joshuaypdx/macbook-t1-support/releases/tag/v0.9.0-rc.3.2)

For the earlier RC3.2 boot-menu baseline and its rollback procedure, see the [boot menu guide](BOOT-MENU-GUIDE.md). For RC5 testing and recovery, see the [RC5 guide](RC5-TEST.md).
