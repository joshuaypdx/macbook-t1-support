# Development roadmap

These are open development and acceptance priorities. The tested pre-releases remain the reference baselines. See the [project homepage](https://github.com/joshuaypdx/macbook-t1-support) for installation paths and the individual release records for completed tests.

## Fedora

- [ ] Exercise fresh RC5 installation, recovery boot and full rollback, and a subsequent real kernel migration on MacBookPro13,2.
- [ ] Validate the experimental per-feature profiles on MacBookPro13,3, MacBookPro14,2 and MacBookPro14,3 while retaining board-specific audio and Wi-Fi gates.
- [ ] Design and test bounded kernel retention while retaining current and previous known-good boot images. Coordinate with independent eGPU support and preserve native Fedora recovery and ordinary offline updates.
- [ ] Investigate suspected suspend/resume kernel panics with stock Fedora, T1 only, eGPU only and the combined setup. Establish cause before proposing driver or boot changes. Pending investigation, disable automatic suspend on the affected combined setup.

## Ubuntu

- [ ] Physically test 0.6.1 on the full profile and guarded experimental profiles, including removal and recovery.
- [ ] Replace the fixed fallback kernel with the user's verified known-good configuration and test kernel update and recovery. Preserve ordinary security updates.

Preserve installation simplicity and dynamic eligibility principles. The ordinary storage medium is a test-environment detail, while a verifiable boot and recovery path is a requirement. Work on [MacBook eGPU Support](https://github.com/joshuaypdx/macbook-egpu-support) remains independent and coordinated where boot management overlaps.
