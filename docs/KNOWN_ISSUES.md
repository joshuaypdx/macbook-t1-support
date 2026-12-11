# Known issues in Fedora RC3.1

This maintenance snapshot uses the RC3 installer workflow. To show the native menu on the next boot, use `sudo grub2-set-bootflag menu_show_once` from Fedora.

After a GNOME Software update adds a kernel, another restart can be needed once the candidate is ready. See [kernel updates](../fedora/OFFLINE-UPDATES.md).

The owner reported a successful RPM upgrade and menu maintenance during the paired T1 RC3.1 and eGPU Alpha 6.2 trial. Those checks did not cover a fresh installation or a new kernel migration. See the [acceptance record](../fedora/ACCEPTANCE.md) and [recovery guide](../fedora/RECOVERY.md).
