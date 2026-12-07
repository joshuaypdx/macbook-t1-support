# Recovery and removal

**Trial hangs or boots to a black screen.** Disconnect the eGPU. Restart and select the ordinary Fedora entry on the external USB disk. The trial is armed for one boot. GRUB normally consumes that one-time selection so the following boot returns to the saved entry. If the trial was already kept, explicitly choose stock Fedora in GRUB. Use an external keyboard for the boot menu if the Touch Bar is unavailable.

**Build failed or was interrupted.** Stay on stock Fedora. Run `mbp132-support status` and review the tail of the build log. The stock image and installed module tree are separate from trial staging. Run `mbp132-support remove` to clean up. If only early staging exists, a new install can archive the failed state after verifying the original saved entry and checking that no alternate entry or trial service exists. A hard interruption after arming can leave the one-shot scheduled. Select stock manually before recovery.

**Remove a prepared, failed or retained trial.** From stock Fedora on the same USB disk run:

```sh
mbp132-support remove
sudo dnf remove mbp132-support
```

The first command requires ROLLBACK, restores the recorded stock selection if the saved entry belongs to this utility, and clears a one-shot only when it belongs to this trial. It removes trial-specific services, firmware, alternate entry, alternate image and active state. Build prerequisites remain. Review DNF's transaction before confirming. Reinstall using the README. An active installation blocks normal package removal. Never force erasure or use rpm --nodeps to bypass recovery.

**Kernel upgrade failed.** Select the most recent verified MacBook T1 entry or the original 7.3.7 MacBook T1 entry. Inspect `mbp132-support update-check` and the candidate build log it names. A failed one-shot is consumed. A missing exact kernel-devel causes the service to wait for it. A recorded build failure requires fixing the cause and using `mbp132-support update-retry`. This rebuilds only the affected candidate. For full removal select ordinary stock Fedora first. Removal cleans the timer, cached source archives and all tracked candidate entries and alternate images.

**Changed or missing boot selection.** Inspect `sudo grub2-editenv /boot/grub2/grubenv list` and `sudo grubby --info=ALL`. The utility leaves an unrelated explicit default or one-shot alone. If stock recovery files are missing, restore the matching Fedora kernel packages and a bootable stock entry before proceeding. For missing state or an unexpected layout, preserve the report and boot entries for manual review.

**Offline update pending.** Inspect `dnf offline status`. Boot stock Fedora and complete the intended update. DNF can retain incomplete transaction state after a failed download. Once you have reviewed it, `sudo dnf offline clean` discards the queued transaction if you explicitly choose to do so. The utility never cleans it automatically.
