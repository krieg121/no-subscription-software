# Software to Keep

**Your software. No monthly bill.**  
Software to keep. Not rent.

Static homepage for Software to Keep and its first Windows product, Money Manager (in development). The design uses pale ice-blue navigation, a midnight hero, light content sections and a small translucent green money accent. The desktop interface is an explicitly labeled concept with illustrative data.

## Source and local preview

`site/` is the complete public document root. No build or hosting runtime is required. Fonts and artwork are self-hosted; font licensing is in `site/assets/FONT-LICENSE.txt`.

From the repository root:

```powershell
python scripts/validate-site.py
node --check site/script.js
python -m http.server 8080 --directory site
```

Open http://localhost:8080. Stop the preview with Ctrl+C.

## Workflow

Create a branch for changes, review the diff, run validation and review the page at desktop and mobile widths. Commit and push, then select a reviewed commit for release. GitHub Actions checks the static files; it does not publish to DreamHost.

Deployments follow [DEPLOYMENT.md](DEPLOYMENT.md): selected Git commit, staging and checksum verification, full backup, publish, verify and retain rollback records. Only `site/` contents go into the public web directory. Do not upload the repository, deployment docs, `.git`, credentials or backups.

The GitHub repository is the source of truth for DreamHost releases. The separate ChatGPT private preview is a design review environment; changes there must be reconciled into this repository before a release.

Money Manager has no published price or release date and no checkout/download flow. This repository contains no application binaries or customer data.

For DreamHost staging follow [STAGING-WEBSITE.md](STAGING-WEBSITE.md). Package with `python scripts/stage_assets.py <FULL_COMMIT_SHA>` and require `--verify-assets` before publishing HTML. Direct copies from site/ omit cache busting.
