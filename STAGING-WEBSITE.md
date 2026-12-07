# Deploy the staging website on DreamHost

Use this runbook to publish a website review copy at `https://staging.softwaretokeep.com/`. Use [DEPLOYMENT.md](DEPLOYMENT.md) for production and the [Money Manager update staging runbook](https://github.com/krieg121/no-subscription-software/blob/40b4807ff05df18267c9ecb29dbd5d1890ace485/MONEY-MANAGER-STAGING.md) for signed Windows updates. Approve each release for its specific destination.

## Prepare the candidate

1. Fetch Git refs and select a reviewed full commit SHA available on the remote. From a clean checkout of that commit, run `python scripts/validate-site.py` and `node --check site/script.js`. Review the homepage and any changed pages at desktop and mobile widths.
2. Archive the public tree with `git archive --format=tar --output=<local-release.tar> <FULL_COMMIT_SHA>:site` and record its SHA-256 with `Get-FileHash -Algorithm SHA256`. Keep the archive outside the source tree or in its ignored release directory.
3. Confirm the **staging** document root and assigned SSH account from the DreamHost panel or a verified hosting record. Use local Windows OpenSSH with the authorized key for that account, as described in [DEPLOYMENT.md](DEPLOYMENT.md). Over SSH, verify the account and resolve the document root. Confirm that it is a distinct staging directory, with no overlap with the production root at `/home/softwaretokeep/softwaretokeep.com`. Stop if the staging destination cannot be confirmed.
4. Inspect the current staging file inventory and record the expected HTTPS behavior for a signed-out visitor and a signed-in reviewer. The last documented staging homepage check returned HTTP 401 anonymously. Preserve the current login and access rules. Record the reviewed SHA, archive hash, exact staging destination, and backup plan before requesting approval to publish that candidate to staging.

## Publish to staging

1. Recheck the commit, local archive hash, and staging destination after approval. Upload the archive with `scp` to a unique staging-site release directory outside both web roots. Verify the remote SHA-256. Check archive paths for absolute paths, traversal, symlinks, and special files before extraction. Extract into the release directory and create a per-file SHA-256 manifest.
2. Review the destination of each file. Keep DreamHost-managed files such as `.dh-diag`, existing access controls such as `.htaccess`, and the Money Manager updater subtree at `downloads/money-manager/windows-x64/tuf/` outside the write list. Stop if a candidate file conflicts with any of those paths or resolves through a destination symlink.
3. Back up the full staging root to a unique UTC-timestamped archive outside both web roots, including hidden files and symlinks without dereferencing them. Verify the archive can be listed. Record the backup path and identify the files the release will add or replace.
4. Copy only the verified website files into the staging document root. Preserve existing files outside the approved write list. Keep release archives, manifests, backups, and credentials outside the web roots.

## Verify and roll back

1. Compare the installed staging files against the per-file manifest. Open `https://staging.softwaretokeep.com/` with normal TLS verification. Confirm the signed-out access behavior matches the preflight check, then use the existing reviewer login if required. Verify the reviewed homepage and changed pages, including assets, navigation, and layout at desktop and mobile widths. An expected login challenge alone leaves the page verification pending.
2. Record the staging URL, commit SHA, archive hash, deployed manifest, backup path, UTC deployment time, and verification results outside the web root. Hand off the staging URL and exact commit for review. A later production deployment requires its own approval and follows [DEPLOYMENT.md](DEPLOYMENT.md).
3. If verification fails after the copy, restore the overwritten staging files from the recorded backup. Remove only files recorded as new for this release whose current hashes still match the release. Preserve hosting and updater paths. Verify the restored bytes and the staging HTTPS behavior, then record the rollback outcome.
