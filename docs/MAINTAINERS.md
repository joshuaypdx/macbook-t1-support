# Maintainer release guide

Keep the [shared homepage](https://github.com/joshuaypdx/macbook-t1-support) current. Use the version-specific instructions and acceptance records for each distribution.

## Ubuntu packages

- Use the source under `src/`, `tests/build-package.sh` and `tests/verify-release.py`. Update package version, release notes, checksums and tests through a pull request.
- The manual **Prepare Ubuntu beta draft** workflow requires an existing tag that matches its checkout. It rebuilds the DEB, compares its bytes to the tagged package, and creates a build attestation for that matching build. If the build differs, investigate or use the manual draft process for a separately accepted external build, recording the actual environment.
- The workflow only creates a draft. Keep the tagged Ubuntu release notes current and review the draft before publication. Run it from the approved commit, for example `gh workflow run release.yml --ref "$tag" -f tag="$tag"`.
- Earlier 0.5.0 physical results do not qualify the 0.6.1 build. Document hardware acceptance by version.

## Fedora packages

Source, native RPM spec, tests and acceptance records are in `fedora/` on the [Fedora branch](https://github.com/joshuaypdx/macbook-t1-support/tree/fedora). Preserve accepted binary and source RPMs, checksums and guides. Use the manual draft process below for external builds. Add build attestations when a controlled CI build job produces the accepted RPM.

## Release provenance and publication

Start with the reviewed commit and passing distribution CI checks. Keep the original build and hardware-tested bytes. Record the public tag commit and the exact build source commit or tree, if different, including documentation-only differences.

Prepare RELEASE-PROVENANCE.md alongside the assets. Include the tag, source commit, build distribution and tool versions, pinned upstream revisions or hashes, acceptance record (tested model, kernel, passed/deferred checks), and SHA-256 of the installer and other assets. Identify unknown historical details plainly. Keep the independent checksum manifest.

1. Create the protected version tag on the approved commit. Verify the remote tag resolves to that commit.
2. Create a draft from the existing tag using the release UI or CLI:
   
   ```sh
   gh release create "$tag" --verify-tag --draft --prerelease --notes-file release-notes.md PACKAGE SOURCE SHA256SUMS RELEASE-PROVENANCE.md
   ```
   
   Substitute the actual filenames and include the installation/recovery guides where supplied.
3. Inspect the draft: download and verify the checksum manifest, the tag, filenames and package/source correspondence. Confirm release notes, acceptance evidence and links agree before publishing.
4. Publish the validated draft. Future immutable releases generate a signed release attestation binding the tag, commit and assets. Verify using `gh release verify "$tag"` and `gh release verify-asset "$tag" FILE`. Keep all existing historical assets unchanged.
5. For actual builds produced in GitHub Actions, use the official attestation action pinned to a full commit SHA, with job-scoped `contents: read`, `id-token: write` and `attestations: write`. Verify with `gh attestation verify FILE --repo OWNER/REPO`. Attest the actual build output. A release attestation establishes release integrity; a downloaded historical artifact does not establish CI build provenance.

Keep the homepage downloads, version-specific guides and compatibility table consistent. Preserve historical version branches and tags. Use pull requests and the required CI gates for active branches.

[GitHub immutable release guidance](https://docs.github.com/en/code-security/concepts/supply-chain-security/immutable-releases) · [Artifact attestation guide](https://docs.github.com/en/actions/how-tos/secure-your-work/use-artifact-attestations/use-artifact-attestations)

## Published release provenance

Find RELEASE-PROVENANCE.md in the assets of each public pre-release.

- [v0.9.0-rc.5](https://github.com/joshuaypdx/macbook-t1-support/releases/tag/v0.9.0-rc.5)
- [v0.9.0-rc.4](https://github.com/joshuaypdx/macbook-t1-support/releases/tag/v0.9.0-rc.4)
- [v0.9.0-rc.3.2](https://github.com/joshuaypdx/macbook-t1-support/releases/tag/v0.9.0-rc.3.2)
- [v0.9.0-rc.3](https://github.com/joshuaypdx/macbook-t1-support/releases/tag/v0.9.0-rc.3)
- [v0.6.1-beta.1](https://github.com/joshuaypdx/macbook-t1-support/releases/tag/v0.6.1-beta.1)
- [v0.6.0-beta.1](https://github.com/joshuaypdx/macbook-t1-support/releases/tag/v0.6.0-beta.1)
- [v0.5.0-beta.1](https://github.com/joshuaypdx/macbook-t1-support/releases/tag/v0.5.0-beta.1)
