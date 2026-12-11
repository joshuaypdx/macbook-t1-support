# Maintainer release guide

Use this guide to maintain the published Ubuntu and Fedora pre-releases. The [original repository setup guide](LAUNCH_GUIDE.md) records the GitHub Desktop workflow.

## For every release

1. Start from the latest `main`. Integrate the accepted changes for the distribution being released and preserve the other implementation and the shared homepage.
2. Record the exact package and source, what passed on hardware, and what remains experimental. Record the test setup for reference. Use the same acceptance criteria across internal SSDs, external SSDs and USB flash drives.
3. For a documentation correction, reuse the tested downloads and their SHA-256 hashes. For a release candidate or beta, publish it as a GitHub pre-release with the matching source, installation guide and recovery instructions.
4. Update the homepage downloads, release references and compatibility table together. Open the public pre-release and verify that each link leads to its intended package or current documentation.

## Documentation and branch lifecycle

- Use the homepage to introduce both distributions. Keep Ubuntu user instructions in [the Ubuntu guide](ubuntu.md) and Fedora user instructions in [the Fedora guide](fedora.md).
- Point each release's notes to its distribution's guide, accepted source directory and checksums. The tagged source and attached documents preserve the release snapshot. Clarify stale notes on the release page and keep the tested assets.
- Give active development branches a short README for the implementation under test and link its current test and recovery instructions. Retire merged branches that have no open work. Use the release tag or saved commit for historical source links.

## Ubuntu package and workflow

- `packages/mbp132-support_0.5.0_all.deb`: the **exact** 12,120-byte beta package tested on the MacBook.
- `src/`: the current integration source and offline tests. Upstream driver repositories are **not** vendored here.
- `tests/verify-release.py`: compares the package payload with the committed source tree before a release.
- `.github/ISSUE_TEMPLATE/`: plain-English feedback and bug-report forms shown automatically in **Issues → New issue**.
- `.github/workflows/ci.yml`: checks code syntax, package/source consistency and source tests on every commit and pull request.
- `.github/workflows/release.yml`: optional manual **Actions → Publish beta release → Run workflow** publishing the vetted `.deb` as a GitHub pre-release. It does not modify anyone's computer.

## Ship an Ubuntu package update

1. Run `tests/build-package.sh` and update `packages/SHA256SUMS`. Run the offline tests and publish hardware results only for configurations actually tested.
2. Replace the `packages/` `.deb` and update `src/` in your *local GitHub Desktop repository*. Ask a maintainer/developer to update `README.md` download filename, compatibility notes, changelog, release notes, and test assertions. Do not rename a package without updating references.
3. Open **GitHub Desktop**. Review changed files, type a commit message and click **Commit to main**, then **Push origin**.
4. On GitHub, open **Actions** and verify the **Check installer package** workflow is green. If it fails, don't publish a release.
5. Optional: use **Actions → Publish beta release → Run workflow**, enter a *new* tag like `v0.6.1-beta.1`. It validates package/source consistency and requires the release tag's base version to match the package version.
6. Keep release notes understandable. Avoid technical changes without hardware validation. Reply to issues with reproducible findings, and label model-specific problems.

GitHub does not have a magic switch that safely rebuilds a Linux kernel driver when Ubuntu changes its ABI. Before each driver update, test the new kernel and the actual speaker/Touch Bar/Wi-Fi behavior.

## Fedora package and workflow

Keep native Fedora source and acceptance records in [`fedora/`](../fedora/). Attach the accepted binary RPM, source RPM and their checksums to the corresponding GitHub pre-release. Link the current [installation guide](../fedora/RC5-TEST.md) and [recovery instructions](../fedora/RECOVERY.md).

## Good public-release practices

- Use one primary installer download per distribution.
- Use **pre-release** for anything not qualified on more models and kernel versions.
- Add a **Security** contact path and private vulnerability reporting before inviting a large audience.
- Don't upload machine logs, screenshots with device serials, proprietary Wi-Fi NVRAM, or external driver binaries without verified redistribution rights.
- Preserve the exact packages and matching source for both distributions.
