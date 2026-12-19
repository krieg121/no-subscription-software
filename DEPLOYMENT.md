# DreamHost deployment from Git

## Verified setup

- Repository: https://github.com/krieg121/no-subscription-software
- Host: vps69933.dreamhostps.com
- User: softwaretokeep
- Port: 22
- Document root: /home/softwaretokeep/softwaretokeep.com
- Windows key: `$env:USERPROFILE\.ssh\softwaretokeep_dreamhost_ed25519`
- Windows OpenSSH key authentication was tested successfully.
- Initial root listing: `.dh-diag` symlink to `/dh/web/diag`, plus empty favicon.gif and favicon.ico. Recheck before deploying.

Use local Windows OpenSSH. An agent in WSL or another environment must explicitly locate a supported SSH client and authorized key access; do not copy private keys between environments. Pass a key to ssh/scp with `-i`, `IdentitiesOnly=yes` and `PreferredAuthentications=publickey`. Let Chris enter any key passphrase locally. Do not print the private key or bypass host-key checking.

## Local checkout

Clone this repository into the chosen local project directory. If a project folder already contains files, inspect it and reconcile them before cloning or copying; do not overwrite it or initialize a nested repository.

```powershell
git clone https://github.com/krieg121/no-subscription-software.git
cd no-subscription-software
```

Normal changes use a branch, local review, validation and a pushed commit. GitHub Actions is validation only. No automatic production deployment is configured, and DreamHost needs no GitHub credentials.

## Prepare a release

1. Fetch current remote refs and inspect the working tree. Require a clean checkout, run the documented checks and select a full reviewed commit SHA present on the remote. Do not deploy a dirty directory or an unreviewed moving branch head.
2. From the repository root run `python scripts/test_stage_assets.py` and `python scripts/stage_assets.py <FULL_COMMIT_SHA> --production`. Use only `releases/production/<FULL_COMMIT_SHA>/site.tar`. Record its SHA-256 using `Get-FileHash -Algorithm SHA256`. The packager rewrites local CSS and JavaScript links in the archived HTML using hashes of the committed asset bytes. Unchanged assets keep their URLs. Keep the accompanying asset-urls.txt private. Raw Git archives and working tree copies skip this step.
3. Connect over SSH and verify `whoami`, document root and current listing. Check that the destination is an ordinary directory at the expected path and `.dh-diag` still points to `/dh/web/diag`.
4. Prepare a precise plan identifying commit, archive checksum, destination and rollback strategy. Wait for Chris's instruction to publish that release. Preparing source or granting SSH access alone is not production approval.

## Publish an authorized release

1. Recheck the working tree, commit, archive checksum and remote state. Stop on unexpected differences.
2. Use a unique staging directory under `/home/softwaretokeep/softwaretokeep-releases/` outside the web root. Upload the archive with scp. Check its remote SHA-256 matches the recorded local checksum before extraction. Reject archive entries with absolute paths, parent traversal, symlinks or special files. Extract only into this release directory.
3. Inventory staged files and compute a per-file SHA-256 manifest. Check `index.html`, CSS, JS and all referenced assets are present. Keep commit/checksum records outside the public directory.
4. Create a full unique UTC-timestamped tar.gz backup under `/home/softwaretokeep/softwaretokeep-backups/`. Include hidden files and preserve symlinks without dereferencing. Verify the backup can be listed; record its exact path. Record which release paths are new versus previously existing so rollback can remove only files introduced by this release.
5. Copy only verified non-HTML release files to the fixed document root first. Use exact archive bytes, without line-ending conversion. Preserve `.dh-diag` and unrelated hosting files. Do not upload `.git`, docs, release archives, manifests containing internal paths or backups to the web root. Do not run broad deletion, `rsync --delete`, or recursive permission changes. Do not follow destination symlinks or write outside the document root.
6. From the same checkout run `python scripts/stage_assets.py <FULL_COMMIT_SHA> --production --verify-assets`. Require a successful exit. This checks the archive and anonymous GET and HEAD requests to https://softwaretokeep.com for every versioned dependency, including GET byte hashes. On any failure leave existing HTML in place and roll back the changed files. Do not loosen access controls.
7. Publish all changed HTML from the verified archive last, including pages with only URL changes. Compare every deployed file with the staged per-file manifest. Verify https://softwaretokeep.com/ with normal certificate checks, the approved headline, CSS, JS, fonts and artwork. Test navigation, project disclosure, FAQ, desktop and mobile layouts where available. A completed upload alone is not successful publication.
8. Record commit SHA, archive hash, backup path, deployed file manifest, timestamp and verification outcome outside the public root. Retain the release and backup for rollback. Do not change DNS, SSL settings, email, users or other sites.

## Rollback

Restore overwritten original files from the recorded backup. Remove only paths recorded as new by this release, and only if their current hashes still match this release (otherwise stop and investigate). Preserve unrelated files and `.dh-diag`. Never delete or replace the whole web root blindly. Verify restored bytes and the live site. Keep the backup and report the failure and rollback outcome.

## Codex CLI preparation prompt

Read AGENTS.md and DEPLOYMENT.md. Inspect this Git repository, verify its remote and current status, fetch, and run the local checks. Use my existing Windows SSH key to inspect the configured DreamHost root. Prepare a release from a specific reviewed remote commit and report its full SHA, archive hash, destination, backup plan and rollback plan. Do not deploy to DreamHost yet. Never read or transmit the private key and preserve .dh-diag.
