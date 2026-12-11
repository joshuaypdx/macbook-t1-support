# Known issues in Fedora RC1

Initial setup and the recovery anchor use the pinned 7.3.7 kernel. Later kernel builds need the exact matching development package.

After a GNOME Software update adds a kernel, another restart can be needed once the candidate is ready. See [kernel updates](../fedora/README.md#kernel-updates).

The RC1 acceptance record includes build-workspace checks and leaves on-device acceptance open. See the [acceptance record](../fedora/ACCEPTANCE.md) and [recovery guide](../fedora/RECOVERY.md).
