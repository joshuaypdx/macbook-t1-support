# Fedora MacBook T1 Support RC4 hardware test

This is the earlier RC4 test guide. Use the [RC5 guide](RC5-TEST.md) for this branch's installer and test steps.

RC4 is a public pre-release for Fedora Workstation 45 x86_64 with the UEFI and GRUB/BLS checks in that release. For current installation guidance, see [RC5](RC5-TEST.md). The RC3.2 release remains the known-good upgrade baseline for **MacBookPro13,2**. Keep its RPM and a working stock Fedora boot entry available. Finish any pending Fedora update before starting.

| Model | RC4 test profile |
| --- | --- |
| MacBookPro13,2 | Existing full profile. Verify in-place upgrade from RC3.2. |
| MacBookPro13,3 and MacBookPro14,3 | Experimental Touch Bar, optional CS8409 audio with Apple subsystem `106b:3900`, optional SPI keyboard backlight. Test Wi-Fi with stock settings. |
| MacBookPro14,2 | Experimental Touch Bar, optional CS8409 audio with Apple subsystem `106b:3600`, optional SPI keyboard backlight. A Wi-Fi calibration trial is available after stock Wi-Fi fails and the BCM43602/Apple `106b:0157` board check passes. |

## Install and start a trial

From the download folder, verify and install the binary RPM.

```sh
sha256sum --ignore-missing -c SHA256SUMS-T1-RC4.txt
sudo dnf install ./mbp132-support-0.9.0-0.4.rc4.fc45.noarch.rpm
mbp132-support
```

Keep external GPUs disconnected for a fresh trial. On MacBookPro13,2, the existing guided workflow keeps an installed RC3.2 setup. On the experimental models, the guided workflow starts a Touch Bar-only test. Run `mbp132-support testing` to see which optional trials are eligible. From stock Fedora, use `mbp132-support trial audio`, `mbp132-support trial wifi`, or `mbp132-support trial backlight` to isolate one feature. Start audio tests muted in GNOME Sound and stop if playback distorts.

The installer schedules one test boot and leaves stock Fedora as the default until you keep the result. After testing, run `mbp132-support` from the trial and choose **Yes** only if the selected features and other hardware behave as expected. To change the selected features, return to stock Fedora and remove the current profile first. Once each feature passes separately, you can test them together with a command such as `mbp132-support trial touchbar audio`.

## Physical acceptance

The MacBookPro13,2 upgrade and connected eGPU startup regression checks passed. The three preview models, fresh installation, recovery, subsequent kernel migration and suspend/resume remain open. The permanent installation health check expects an associated Wi-Fi connection and can report an error on Ethernet alone. [Acceptance record](ACCEPTANCE.md)

| Test | Pass criteria |
| --- | --- |
| MacBookPro13,2 upgrade from RC3.2 | Existing preferred and recovery kernels, boot entries, and updater remain available. Touch Bar, backlights, audio, microphone and Wi-Fi still work. Separately verify a normal connected eGPU boot on an existing combined setup. |
| Touch Bar on each preview model | Test the camera before and after, then Escape, function and media keys, brightness controls, keyboard and trackpad. Check a return to stock Fedora. |
| Optional trials | Test one feature per boot. Test speakers, headphones and microphone separately at low volume. Test Wi-Fi association, transfer and reconnection with stock settings first. Test backlight after a cold boot where the stock SPI control exists. |
| Kernel maintenance and recovery | Keep a working preview profile. Apply one normal Fedora Software kernel update and allow the extra restart for the trial. Confirm only the selected features carry forward, and boot the previous profile and stock Fedora from GRUB. Check that an abandoned trial returns to stock. |
| Removal | From stock Fedora, remove the preview and verify the original stock entry, image and command line. On MacBookPro13,2, check the retained independently installed eGPU setup before removing either product. |

Record the model, kernel, selected features and worked/partial/failed results for each test. Select stock Fedora from GRUB to recover from a failed preview boot. From stock, run `mbp132-support remove` before erasing the RPM. To return a MacBookPro13,2 upgrade to RC3.2, use the verified RC3.2 RPM with `sudo rpm -U --oldpackage --nopre ./mbp132-support-0.9.0-0.3.rc3.3.fc45.noarch.rpm`. Use the retained profile and the recovery guide if startup fails.

Keep the boot drive with the Mac used to create an experimental profile. Suspend and resume are outside this acceptance plan.
