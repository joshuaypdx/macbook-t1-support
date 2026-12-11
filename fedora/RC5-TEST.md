# Fedora T1 Support RC5 physical acceptance

RC5 is an unpublished test build for Fedora Workstation 45 on Intel T1 MacBook Pros. Use an existing standard Fedora installation, the previously validated external Fedora drive, or a spare drive. No macOS partition changes or erase are required. Skip the internal-drive hardware check if the only internal installation is macOS.

## Try it

1. Put the RPMs, this guide and the checksum file in one folder. Run `sha256sum -c SHA256SUMS-T1-RC5.txt`.
2. From your normal Fedora session, install the binary RPM. Use the package manager or run `sudo dnf install ./mbp132-support-0.9.0-0.5.rc5.fc45.noarch.rpm`. If Software is already applying an offline update, let it finish.
3. Run `mbp132-support`, review the detected fixes and accept the trial. Restart once when ready. The stock Fedora entry stays available.
4. Try the features the installer lists. Start audio muted in GNOME Sound and raise the volume slightly. Test Escape on the Touch Bar and connect to Wi-Fi if its fix was selected.
5. Run `mbp132-support` again. Choose **Keep this setup** if it works, or **Restore original setup** to schedule stock Fedora. After restoring, run the command again from stock Fedora to finish cleanup. If a trial fails before the desktop, restart and select stock Fedora from GRUB if needed.

On a fresh installation, use `mbp132-support trial touchbar` (or `audio`, `wifi`, `backlight`, or a space-separated combination) to try specific fixes. The three additional T1 models are experimental. Start with Touch Bar. Try Wi-Fi calibration only when stock Wi-Fi fails and the installer identifies the matching board. An unassociated radio is informational in an already-kept profile, but association is still needed to verify a trial that changes Wi-Fi.

## Record these results

| Check | Expected result |
| --- | --- |
| Fresh setup on stock Fedora | Use the existing external drive or an already available internal Fedora installation. One restart reaches the trial. Stock Fedora remains selectable. Test Keep and use a separate trial or test installation for Restore. |
| Upgrade from a working RC4 setup | The existing profile, recovery kernel and update timer remain. Run the guided command before and after a normal restart. Ethernet-only use reports Wi-Fi as unassociated without failing the permanent health check. |
| Recovery and automatic maintenance | Boot the original Fedora entry. On a test installation, perform one normal GNOME Software kernel update. After a candidate is ready, one additional restart can be needed. Verify that the known-good entry stays available and the new profile is kept only after successful checks. |
| Independent eGPU coexistence | With an already configured eGPU setup, cold-boot with the enclosure connected and verify T1 features, graphics and the saved startup preference. Use stock Fedora when creating a first T1 trial. |

The standard path uses Fedora GRUB/BLS with a native one-time environment on a plain ext-family boot filesystem. The root filesystem and drive transport are independent of this requirement. RC5 does not qualify Secure Boot with unsigned driver modules, experimental hardware profiles, suspend/resume or arbitrary GRUB layouts.

If rollback is needed, restore from stock Fedora before uninstalling. The RC4 release remains available for an existing deployment. Collect diagnostics with `mbp132-support status` and review the report before sharing it.

