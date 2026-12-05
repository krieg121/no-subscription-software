# Money Manager Windows update staging

This handoff covers the 0.9.7 updater baseline and the 0.9.8 test patch on `staging.softwaretokeep.com`. Follow the approval, backup, and rollback process in [DEPLOYMENT.md](DEPLOYMENT.md). The release owner supplies the signed installers, generated feed, signed inventory, and independently approved publisher fingerprint. Production website deployment is outside this staging exercise.

## Staging access

An anonymous HTTPS request to both the staging homepage and the update manifest URL returned HTTP 401 on December 5, 2026. The Money Manager client expects direct HTTPS responses without authentication challenges or redirects. Before deployment, verify how authentication is applied on the staging host and review an exception limited to the exact files below. Keep the staging homepage and other protected content behind the existing authentication. If the host cannot make such a narrow exception, stop and review the hosting configuration before uploading.

| File | Staging URL |
| --- | --- |
| Signed baseline | https://staging.softwaretokeep.com/downloads/money-manager/windows-x64/MoneyManager-0.9.7-win-x64.exe |
| Signed patch | https://staging.softwaretokeep.com/downloads/money-manager/windows-x64/MoneyManager-0.9.8-win-x64.exe |
| Generated update offer | https://staging.softwaretokeep.com/downloads/money-manager/windows-x64/latest.json |

## Publish and verify

1. Confirm the release owner authorized staging and supplied both production-signed, timestamped EXEs, `signed-files.json`, and the generated `latest.json`. Keep the inventory and any backup outside the document root. Capture the previous feed and access configuration for rollback.
2. Upload the two versioned EXEs first. Serve them as `application/octet-stream`. Keep the bytes at those URLs immutable.
3. From Windows, make fresh HTTPS requests to the exact EXE URLs without credentials or redirect following. Require HTTP 200. Check the downloaded sizes and SHA-256 digests against `signed-files.json`. Run `signtool verify /pa /all /tw /v` on each downloaded installer and compare its leaf certificate SHA-256 with the independently approved publisher fingerprint.
4. Verify the generated feed contains exactly the expected case-sensitive fields `format`, `version`, `notes`, `installer`, `sha256`, and `bytes`. Confirm format 1, version 0.9.8, basename `MoneyManager-0.9.8-win-x64.exe`, and the size and digest of the signed patch. Publish the feed by atomic replacement after the installer checks pass. Serve it as UTF-8 JSON with cache revalidation.
5. Fetch `latest.json` without credentials or redirect following. Require HTTP 200 and compare the response bytes with the generated file. Confirm the homepage still challenges an anonymous request and directory listing exposes no release files. Send the staged URLs and signed inventory to the VM session for the in-app update with a fictional ledger.

If a deployment check fails after the feed was published, restore the previous offer and access configuration, or withdraw the new offer when there was no prior feed. Follow the recorded rollback plan for any newly introduced files.
