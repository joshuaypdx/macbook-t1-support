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

The initial verified kernel remains the recovery anchor. This release uses a managed DNF5 configuration drop-in with `installonly_limit=0` while a profile exists, replacing the fixed 7.3.7 package dependencies. This disables automatic pruning of installed kernels so normal updates can accumulate alongside the verified anchor. Check free space in /boot when updating. An explicit kernel erase or a DNF override can defeat retention. Rollback removes the managed drop-in if its contents still match.

When GNOME Software's **Restart & Update** installs a new kernel, the first desktop boot can use the last verified MacBook kernel while the update worker builds and checks the candidate. After `mbp132-support update-check` shows the candidate staged, **one additional normal restart** tries the new kernel. The worker promotes it after its driver, audio and Wi-Fi checks pass. The owner confirmed automatic migration from 7.3.7 to 7.3.8 on a physical MacBook with RC2. A rejected or unsuccessful update leaves a verified fallback. See [offline kernel updates](OFFLINE-UPDATES.md) for the workflow and the [acceptance record](ACCEPTANCE.md) for results by version.

## Maintainer commands

The guided command covers everyday use. Advanced options remain available for troubleshooting. Run `mbp132-support --help` for the list. Build the RPM and SRPM on Fedora 45 with `rpmbuild -ta mbp132-support-0.9.0-rc4.tar.gz`. The binary RPM is unsigned.


## Startup menu

Run `mbp132-support tidy-menu` after upgrading to refresh the T1 labels. Fedora keeps ownership of its stock kernel, rescue and firmware entries. The stock Fedora boot leaves the T1 runtime units inactive. See the [boot menu guide](BOOT-MENU-GUIDE.md) for the RC3.2 baseline and recovery options.
