# Fedora RC5 · GNOME Software offline kernel updates

## What to expect

Use **Restart & Update** in GNOME Software as usual. When the update includes a new kernel, Fedora can return you to the desktop on the last verified MacBook kernel while it builds and checks a candidate in the background. Once the candidate is ready, one more normal restart lets Fedora try it. Run `mbp132-support update-check` to see whether a candidate has been staged. If it passes the existing checks after boot, it can become the default. If the build or trial fails, the verified rollback entry remains available. Updates that do not introduce a kernel do not add a MacBook restart.

The owner confirmed the 7.3.7-to-7.3.8 migration on RC2. The extra restart is an accepted release limitation.

The RC4-to-RC5 upgrade and connected eGPU startup passed on MacBookPro13,2. Fresh hardware installation, recovery boot, subsequent kernel migration and the three experimental model profiles were outside that run. See the [acceptance record](ACCEPTANCE.md) for the full test scope.

## Earlier RC3 engineering checks

A disposable Fedora 45 userspace ran an actual DNF5 5.4.6.0 offline transaction with real RPM scriptlets and reboot suppressed. During the probe RPM's `%posttrans`, the `/system-update` symlink was already gone, but DNF5 still recorded `transaction-incomplete`. The unmodified RC3 guard correctly deferred. When DNF5 finished normally, it reported that no transaction was stored. A separate boot-selection fixture using the same in-progress state verified that the worker preserved the known-good default, did not arm an unverified candidate, and staged a one-shot candidate on a subsequent scan after the state cleared. These checks exercised userspace ordering and the boot-selection logic. The userspace check and boot-selection fixture exercised the RC3 update sequence. The [acceptance record](ACCEPTANCE.md) lists the physical tests by release.

## Native integration points reviewed

| Integration point | RC3 decision |
| --- | --- |
| Fedora `kernel-install` | Fedora invokes it from the kernel RPM's `%posttrans`. It can prepare the stock kernel entry, and the existing RC3 hook can restore the verified default if Fedora selected the new stock entry. This still runs within the RPM update, and DNF5 has not confirmed success. Seeing the symlink disappear is insufficient to arm a boot. |
| Stock akmods | The installed Fedora 45 akmods hook explicitly skips its per-kernel build in the offline update target. Its normal boot service builds modules for the running kernel. That timing is too late to change the initramfs already used for that boot. RC3 continues to use the akmods build tools without installing external module RPMs during the update. |
| Another service ordered after DNF5 | DNF5 requests reboot as part of its own offline service, after successful cleanup. Service ordering alone does not establish a reliable post-transaction, pre-reboot window for a driver build. RC3 leaves shutdown and reboot under Fedora's control. |
| Libdnf5 Actions plugin | A synchronous `post_transaction` action is a plausible native follow-up. The upstream callback is still inside the DNF transaction function and can run after a failed RPM transaction. A production hook would need a reliable success check and a bounded, build-only worker that never calls DNF or installs RPMs under the parent transaction's locks. No plugin or shutdown inhibitor is shipped by RC3. |

To test a future migration, start from a verified kernel on the physical MacBook, install a normal kernel update with GNOME Software, and confirm that a responsive desktop boots on the intended new kernel with the expected loaded module fingerprints and working audio, Wi-Fi and Touch Bar. Test a missing exact kernel-devel package and a failed build or initramfs verification. In each failure case the OS update should finish and the previously verified kernel should still boot.

[Systemd offline update sequence](https://www.freedesktop.org/software/systemd/man/latest/systemd.offline-updates.html) · [DNF5 offline commands](https://dnf5.readthedocs.io/en/latest/commands/offline.8.html) · [Kernel installation hooks](https://www.freedesktop.org/software/systemd/man/latest/kernel-install.html) · [Libdnf5 Actions plugin](https://dnf5.readthedocs.io/en/latest/libdnf5_plugins/actions.8.html) · [DNF5 transaction implementation reviewed](https://github.com/rpm-software-management/dnf5/blob/8f084a0221c64897379d58ea21de659f87e57beb/libdnf5/base/transaction.cpp)
