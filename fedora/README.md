# MacBook T1 Support for Fedora 45 · 0.9.0 RC4

RC4 preserves the MacBookPro13,2 full profile and adds experimental per-feature trials on MacBookPro13,3, MacBookPro14,2 and MacBookPro14,3. Physical acceptance of the new profiles is pending. See [RC4 compatibility, installation and acceptance](RC4-TEST.md).

The Fedora build uses the documented external USB drive with Btrfs, GRUB/BLS and its own EFI partition. Start fresh setup in stock Fedora. The RPM and trial modules are unsigned.

Match the audio codec and board subsystem before enabling experimental audio. Use stock Wi-Fi on the 15-inch models. Only MacBookPro14,2 can try preview Wi-Fi calibration after confirming stock Wi-Fi fails and matching the specified Broadcom and Apple IDs. Model and subsystem checks are collected in `hardware-policy` using the same identifiers as Ubuntu 0.6.1. Fedora's boot and update code uses one feature list across the initial trial, verification and automatic rebuilds.

## Install and try the hardware fixes

1. In GNOME Software, finish installing Fedora updates. **Restart into the updated Fedora kernel** before starting the first trial. Make sure you have an internet connection for build dependencies and driver sources.
2. Install the RC4 binary RPM with your package manager. If you install it from Terminal in the download folder, use `sudo dnf install ./mbp132-support-0.9.0-0.4.rc4.fc45.noarch.rpm`. Installing the RPM gives you the utility. It applies hardware support when you run it and approve a trial.
3. Open Terminal and run the same command whenever you need setup, testing, or recovery:

   ```sh
   mbp132-support
   ```

The installer checks your system and explains the fixes before asking permission. It builds a separate boot image for the running Fedora kernel using the exact matching kernel-devel package. Fedora's stock entry remains the default while the trial gets one boot. Restart when prompted, or let the trial start at your next restart.

On the full profile, check the Touch Bar, keyboard backlight, display brightness, Wi-Fi, speakers and microphone. On experimental profiles, use the selected feature tests in the RC4 guide. Use GNOME Sound for audio. Start muted and raise software volume slightly. Raw ALSA hw/plughw outputs bypass volume control.

Run **`mbp132-support`** again. After checking the loaded drivers, it asks how the hardware worked:

| Choice | Result |
| --- | --- |
| **Yes** | Keep the verified hardware profile and enable automatic kernel maintenance. |
| **No** | Schedule one boot into original Fedora. Restart and run the command again to finish cleanup. |
| **More testing** | Schedule one more temporary boot. Stock Fedora stays the default until you confirm a working trial. |

If Fedora returns to stock after an interrupted or failed trial, run the same command to retry, save diagnostics, or remove the trial. Once support is permanent, the command shows health and offers hardware testing, diagnostics or removal. Upgrading an installed RPM preserves the confirmed profile and automatic kernel maintenance.

## Offline updates and kernel maintenance

A valid pending DNF5 offline update must be handled from stock Fedora before changing boot selection. If DNF5 says the package database changed and invalidated the offline transaction, the installer can offer cleanup. Type `CLEAR STALE` to discard the invalid transaction and its cached downloads. Prepare the update again after the installer finishes. See the recovery guide for ambiguous state or an existing boot trigger.

The initial verified kernel remains the recovery anchor. RC3 uses a managed DNF5 configuration drop-in with `installonly_limit=0` while a profile exists, replacing the fixed 7.3.7 package dependencies. This disables automatic pruning of installed kernels so normal updates can accumulate alongside the verified anchor. Check free space in /boot when updating. An explicit kernel erase or a DNF override can defeat retention. Rollback removes the managed drop-in if its contents still match.

When GNOME Software's **Restart & Update** installs a new kernel, the first desktop boot can use the last verified MacBook kernel while the update worker builds and checks the candidate. After `mbp132-support update-check` shows the candidate staged, **one additional normal restart** tries the new kernel. The worker promotes it after its driver, audio and Wi-Fi checks pass. The owner confirmed automatic migration from 7.3.7 to 7.3.8 on a physical MacBook with RC2. RC3's installer and retention changes still need physical acceptance. See [Offline kernel updates](OFFLINE-UPDATES.md) for the release limitation and test details. A rejected or unsuccessful update leaves a verified fallback. See the acceptance record for tests completed and outstanding physical validation.

## Maintainer commands

The guided command covers everyday use. Advanced options remain available for troubleshooting. Run `mbp132-support --help` for the list. Build the RPM and SRPM on Fedora 45 with `rpmbuild -ta mbp132-support-0.9.0-rc4.tar.gz`. The binary RPM is unsigned.

## RC3.1 startup menu

Complete the RC3 baseline recovery exercises before installing this maintenance build. Upgrade from the verified RC3 RPM using DNF. A retained installation can boot as before. Run mbp132-support tidy-menu after baseline recovery is confirmed. It shortens verified T1 labels and archives older failed T1 entries with a .conf.disabled suffix. Verified entries and stock Fedora kernels remain accessible. Run sudo grub2-set-bootflag menu_show_once before restarting to see Fedora's native menu, or hold left Shift at startup.

If eGPU Alpha 6.1 is installed, restage its startup profile with Alpha 6.2 to restore Fedora's automatic menu visibility.

## RC3.2 boot labels and stock Fedora

After upgrading, run mbp132-support tidy-menu to name the existing verified profile Fedora with MacBook Pro T1 Support. Existing BLS IDs and verified kernel configurations remain in place. Fedora owns the stock kernel, rescue and firmware entries. The stock Fedora path lacks the T1 kernel flag, so the T1 runtime units and timed reconciliation stay inactive there. The kernel-install hook remains available for kernel maintenance.
