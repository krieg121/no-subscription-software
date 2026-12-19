# Software to Keep

- The public static website lives in `site/`. There is no build step.
- Preserve the approved copy: "Your software. No monthly bill." and "Software to keep. Not rent."
- Preserve pale ice-blue navigation, midnight hero, light content sections and readable typography.
- Money Manager is in development. Do not invent pricing, launch dates, testimonials, customers or unverified features. Keep interface concepts labeled.
- Validate changes with `python scripts/validate-site.py` and `node --check site/script.js`. Review responsive layout and changed interactions when browser preview is available.
- Git commits are the release source. Follow DEPLOYMENT.md. A push or CI success does not authorize production publication by itself.
- Never read or commit private keys, passwords, environment files or backups. Use an existing local key only through the SSH client. Do not disable host-key or HTTPS verification.
- Preserve DreamHost `.dh-diag` exactly. Never use broad deletion, `rsync --delete`, or recursive permission changes. Change no other website, DNS, email or hosting configuration.
- Deployment authorization must identify the reviewed commit. Back up before publishing, verify deployed bytes and HTTPS, and record rollback details.

For DreamHost staging follow [STAGING-WEBSITE.md](STAGING-WEBSITE.md). Package with `python scripts/stage_assets.py <FULL_COMMIT_SHA>` and require `--verify-assets` before publishing HTML. Direct copies from site/ omit cache busting.
