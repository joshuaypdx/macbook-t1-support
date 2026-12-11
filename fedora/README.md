# MacBook T1 Support for Fedora 45 · 0.9.0 RC5

RC5 runs the guided trial on standard Fedora installations on internal or external drives. Fedora’s existing boot files and recovery path must be verifiable. The MacBookPro13,2 full profile remains the baseline, and MacBookPro13,3, MacBookPro14,2 and MacBookPro14,3 remain experimental. See the [RC5 installation and acceptance guide](RC5-TEST.md).

Install the binary RPM, run `mbp132-support` and follow the prompts. Eligible fixes are prepared together for one restart. If a hardware check fails before staging, other eligible fixes can still be tried. The installer uses a separate boot image and keeps stock Fedora available.

After testing, run the command again and choose **Keep this setup** or **Restore original setup**. The same command shows health and recovery choices after upgrades. An existing confirmed RC4 profile and its automatic maintenance settings carry forward. The RPM and trial modules are unsigned.

## Offline updates and kernel maintenance

A valid pending DNF5 offline update must be handled from stock Fedora before changing boot selection. If DNF5 says the package database changed and invalidated the offline transaction, the installer can offer cleanup. Type `CLEAR STALE` to discard the invalid transaction and its cached downloads. Prepare the update again after the installer finishes. See the recovery guide for ambiguous state or an existing boot trigger.

The initial verified kernel remains the recovery anchor. RC3 uses a managed DNF5 configuration drop-in with `installonly_limit=0` while a profile exists, replacing the fixed 7.3.7 package dependencies. This disables automatic pruning of installed kernels so normal updates can accumulate alongside the verified anchor. Check free space in /boot when updating. An explicit kernel erase or a DNF override can defeat retention. Rollback removes the managed drop-in if its contents still match.

When GNOME Software's **Restart & Update** installs a new kernel, the first desktop boot can use the last verified MacBook kernel while the update worker builds and checks the candidate. After `mbp132-support update-check` shows the candidate staged, **one additional normal restart** tries the new kernel. The worker promotes it after its driver, audio and Wi-Fi checks pass. The owner confirmed automatic migration from 7.3.7 to 7.3.8 on a physical MacBook with RC2. RC3's installer and retention changes still need physical acceptance. See [Offline kernel updates](OFFLINE-UPDATES.md) for the release limitation and test details. A rejected or unsuccessful update leaves a verified fallback. See the acceptance record for tests completed and outstanding physical validation.

## Maintainer commands

The guided command covers everyday use. Advanced options remain available for troubleshooting. Run `mbp132-support --help` for the list. Build the RPM and SRPM on Fedora 45 with `rpmbuild -ta mbp132-support-0.9.0-rc5.tar.gz`. The binary RPM is unsigned.

## RC3.1 startup menu

Complete the RC3 baseline recovery exercises before installing this maintenance build. Upgrade from the verified RC3 RPM using DNF. A retained installation can boot as before. Run mbp132-support tidy-menu after baseline recovery is confirmed. It shortens verified T1 labels and archives older failed T1 entries with a .conf.disabled suffix. Verified entries and stock Fedora kernels remain accessible. Run sudo grub2-set-bootflag menu_show_once before restarting to see Fedora's native menu, or hold left Shift at startup.

If eGPU Alpha 6.1 is installed, restage its startup profile with Alpha 6.2 to restore Fedora's automatic menu visibility.

## RC3.2 boot labels and stock Fedora

After upgrading, run mbp132-support tidy-menu to name the existing verified profile Fedora with MacBook Pro T1 Support. Existing BLS IDs and verified kernel configurations remain in place. Fedora owns the stock kernel, rescue and firmware entries. The stock Fedora path lacks the T1 kernel flag, so the T1 runtime units and timed reconciliation stay inactive there. The kernel-install hook remains available for kernel maintenance.
