# MacBook T1 Support for Fedora 45 · 0.9.0 RC5

RC5 runs the guided trial on standard Fedora installations with a verifiable boot configuration and recovery path. The MacBookPro13,2 full profile passed the RC4-to-RC5 upgrade. MacBookPro13,3, MacBookPro14,2 and MacBookPro14,3 remain experimental.

[Download the RC5 binary RPM](https://github.com/joshuaypdx/macbook-t1-support/releases/download/v0.9.0-rc.5/mbp132-support-0.9.0-0.5.rc5.fc45.noarch.rpm) · [Release assets and checksums](https://github.com/joshuaypdx/macbook-t1-support/releases/tag/v0.9.0-rc.5) · [Fedora user guide](../docs/fedora.md) · [Install and test](RC5-TEST.md) · [Recovery](RECOVERY.md)

Install the binary RPM, run `mbp132-support` and follow the prompts. Eligible fixes are prepared together for one restart. If a hardware check fails before staging, other eligible fixes can still be tried. The installer uses a separate boot image and keeps stock Fedora available.

After testing, run the command again and choose **Keep this setup** or **Restore original setup**. The same command shows health and recovery choices after upgrades. An existing confirmed RC4 profile and its automatic maintenance settings carry forward. The RPM and trial modules are unsigned.

## Offline updates and kernel maintenance

A valid pending DNF5 offline update must be handled from stock Fedora before changing boot selection. If DNF5 says the package database changed and invalidated the offline transaction, the installer can offer cleanup. Type `CLEAR STALE` to discard the invalid transaction and its cached downloads. Prepare the update again after the installer finishes. See the recovery guide for ambiguous state or an existing boot trigger.

The initial verified kernel remains the recovery anchor. T1 Support uses a managed DNF5 configuration drop-in with `installonly_limit=0` while a profile exists. This disables automatic pruning of installed kernels so normal updates can accumulate alongside the verified anchor. Check free space in `/boot` when updating. An explicit kernel erase or a DNF override can defeat retention. Rollback removes the managed drop-in if its contents still match.

When GNOME Software’s **Restart & Update** installs a new kernel, the first desktop boot can use the last verified MacBook kernel while the update worker prepares the candidate. After `mbp132-support update-check` shows the candidate staged, **one additional normal restart** tries it. The worker promotes the new kernel after the selected feature checks pass. The previous verified boot remains available if the trial fails. [Offline updates](OFFLINE-UPDATES.md) · [Physical acceptance record](ACCEPTANCE.md)

## Maintainer commands

The guided command covers everyday use. Advanced options remain available for troubleshooting. Run `mbp132-support --help` for the list. Build the RPM and SRPM on Fedora 45 with `rpmbuild -ta mbp132-support-0.9.0-rc5.tar.gz`. The binary RPM is unsigned.

## Startup and stock Fedora

The guided installer keeps native Fedora entries available. For menu naming and the location of recovery options, see the [boot menu guide](BOOT-MENU-GUIDE.md). For an earlier version, follow its tagged instructions. [RC3.2 recovery release](https://github.com/joshuaypdx/macbook-t1-support/releases/tag/v0.9.0-rc.3.2)
