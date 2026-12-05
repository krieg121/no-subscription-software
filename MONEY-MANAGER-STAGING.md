# Money Manager Windows update staging

Use this runbook for the signed Windows x64 update test on DreamHost staging. Follow the review, authorization, backup, and rollback process in [DEPLOYMENT.md](DEPLOYMENT.md). Select the reviewed website commit and the final signed release inventory before deploying.

The 0.9.7 → 0.9.8 VM qualification used the QA channel, a disposable trust root, and a loopback feed. The staging test requires installers built for the staging channel with a matching embedded root and signed target policy. Obtain the final Authenticode-signed and timestamped installers, signed TUF repository, release inventory, and independently approved signer identities from the release owner. The qualified QA hashes are evidence for the loopback test. Derive staging hashes and target names from the final signed staging bytes.

## Staging access

The configured base URL is `https://staging.softwaretokeep.com/downloads/money-manager/windows-x64/tuf/`. The matching directory below the staging document root is `downloads/money-manager/windows-x64/tuf/`.

On December 5, 2026, anonymous HTTPS requests to the staging homepage and the TUF timestamp URL both returned HTTP 401. Review a scoped access exception for the two public TUF directories, `metadata/` and `targets/`, on the **staging** virtual host. Keep the homepage and all other protected content behind the existing login. Allow direct anonymous HTTPS GETs for release files and return a genuine anonymous 404 for the next unpublished root. Disable directory listing and keep the update directory clear of private files. Check that the site does not redirect, challenge, or rewrite these requests.

Append the paths below to the base URL. These are the paths from the qualified repository. Use the signed staging inventory for the final versions and installer name.

| Relative path | Expected behavior |
| --- | --- |
| `metadata/1.root.json` | HTTP 200. Public copy of the bootstrap root. The installed baseline starts from its embedded root and requests the next version. |
| `metadata/2.root.json` | HTTP 200 when published. Retain every numbered root for clients catching up across rotations. |
| `metadata/3.root.json` | HTTP 404 while root 3 is unpublished. Test the equivalent probe for the first unpublished root in the staging repository. |
| `metadata/timestamp.json` | HTTP 200 after activation. Revalidate this mutable file or use a short cache lifetime. |
| `metadata/1.snapshot.json` | HTTP 200 for the version selected by the signed timestamp. |
| `metadata/1.targets.json` | HTTP 200 for the version selected by the signed snapshot. |
| `targets/<lowercase-sha256>.MoneyManager-0.9.8-win-x64.exe` | HTTP 200. Keep the exact case and hash prefix for the final signed patch. |

In the qualified QA repository the last path was `targets/e1376889b257272fd3b5880845b9ad534b4be2d5382240f20199f0acf1f4d090.MoneyManager-0.9.8-win-x64.exe`. The baseline installer is a separate fresh-install artifact. Its staging delivery location must come from the release inventory.

## Verify and publish

1. Prepare the signed release outside the document root. Verify both installers with Windows Authenticode, including the trusted timestamp and the SHA-256 of the DER-encoded signer certificate. Verify the TUF chain from the exact root embedded in the staging baseline. Where the root rotates, verify each successor against both the old and new root thresholds. Confirm the expected product, staging channel, version, metadata expiry, target size and digest, and authorized Authenticode signer.
2. Inventory and back up the existing staging files and scoped access configuration. Upload the final installer target first, then numbered root files in ascending order, then versioned targets metadata and versioned snapshot metadata. Stage uploads under temporary names and place them with same-filesystem renames. Retain previous numbered roots, versioned metadata, and hash-prefixed targets. Preserve their bytes at their published URLs.
3. Fetch each dependency over HTTPS without credentials or redirect following. Require HTTP 200 for published files and HTTP 404 for the first unpublished root. Compare the downloaded lengths and SHA-256 digests with the verified staging inventory. Confirm that directory listing is unavailable and that the staging homepage still challenges an anonymous request.
4. **Publish `metadata/timestamp.json` last** by atomic replacement. Fetch it anonymously, compare its bytes, and run a read-only TUF refresh from the intended client's embedded root. Verify that the live chain advertises the exact signed installer. Hand the staging baseline, URLs, and verified inventory to VM Codex for the in-app update with a fictional ledger.
5. Record the release inventory, timestamp version and expiry, HTTP verification, backup location, and VM result. Refresh signed metadata before expiry. Keep signing keys, receipts, backups, and databases outside the public tree.

If verification fails before timestamp publication, keep the existing timestamp in place. If a bad timestamp was published, withdraw it to stop new offers or publish corrected, freshly signed metadata with advancing versions. Clients that already accepted a newer timestamp can reject an older timestamp as a rollback. Keep immutable dependencies in place while recovering.
