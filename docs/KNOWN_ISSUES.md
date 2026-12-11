# Known issues in Fedora RC4

The permanent-installation health check can report an error on Ethernet when Wi-Fi is unassociated. Connect to Wi-Fi and rerun the check.

After a GNOME Software update adds a kernel, another restart can be needed once the candidate is ready. See [kernel updates](../fedora/OFFLINE-UPDATES.md).

The in-place upgrade and connected eGPU startup passed on MacBookPro13,2. The three experimental model profiles, fresh installation, recovery boot, subsequent kernel migration and suspend/resume remained open. See the [acceptance record](../fedora/ACCEPTANCE.md) and [recovery guide](../fedora/RECOVERY.md).
