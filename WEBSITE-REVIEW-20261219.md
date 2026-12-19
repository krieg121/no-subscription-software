# Public homepage review — December 19, 2026

Prepared from production `6eebe9ac6bbbaa04e3bda43a6d37d840bd55800b` and the approved homepage preview `c6c5431a51b094b772bdcd4b56b8a681287600d5`.

Read-only HTTPS checks confirmed that production and staging homepage HTML match those respective revisions after newline normalization. Both returned HTTP 200 from this environment. This does not establish the access controls on other staging paths.

## Proposed public change

- Cream, emerald and navy homepage, with upright matching headline typography, quieter masthead and tighter spacing.
- Existing real app screenshot enlarged in a plain sage surround; preserved green banknotes/coins artwork. The image remains sample-ledger data, not a new release screenshot.
- Accessible full-size screenshot dialog with Close, Escape and focus return; image-link fallback without JavaScript.
- Subtle navigation underline, keyboard focus and reduced-motion support.
- $49.99 one-time price, development disclosure and explicit purchases-closed message.
- Ownership/pricing comparison retained; clearer optional SimpleFIN description.
- Planned iPhone/Android and local Wi-Fi sync section, without release dates.
- Public links use local sections and the existing privacy page instead of protected staging product/support destinations. No checkout, download, test-product or demo link is added.
- Existing production canonical metadata, optional analytics script, privacy controls, robots and sitemap retained. No hosting, WordPress or WooCommerce state was modified.

## Pricing evidence

Checked December 19, 2026:

- YNAB: https://www.ynab.com/pricing — $109 USD annually, plus applicable tax.
- Quicken: https://www.quicken.com/products/pricing-comparison-products — regular Simplifi rate $6.99/month, annual billing; promotional pricing can differ.
- SimpleFIN: https://beta-bridge.simplefin.org/ — $15/year plus tax, paid directly to SimpleFIN.

This table compares prices and billing, not equivalent product capabilities.

## Validation and release gate

Local HTML asset/fragment validation, JavaScript syntax checks and whitespace checks passed. No purchase/download endpoints exist in the proposed homepage.

Desktop/mobile visual and interactive browser checks remain pending: the available browser executable was incomplete and browser downloads were denied by the environment. Review at 1440, 768, 390 and 320 pixels; check the mobile menu, nav focus, reduced motion, screenshot Close/Escape/focus return and no-JavaScript fallback.

Production and staging remain unchanged. This is a draft for review, not a deployment authorization request. Before publication, complete visual review, select the final remote commit, archive only `site/`, and follow DEPLOYMENT.md with checksum verification, a full backup and a recorded rollback manifest. Authorized DreamHost SSH access is not available in this environment; do not copy private keys here.
