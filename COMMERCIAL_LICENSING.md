# Commercial licensing for Mimi

**Standard internal deployment · USD (2^n pricing)**

The [Mimi Noncommercial License 1.0](LICENSE) lets you evaluate Mimi without
an account, an API key or an activation server. The source is available
for inspection. Commercial use requires a separate written grant.

## Evaluating Mimi at a for-profit organization

You can evaluate Mimi internally for up to **30 days**. Count from your
organization's first use for this evaluation. You can test the CLI and
Super Mimi A with an internal project or a non-blocking CI job to decide
whether to adopt them. If your team relies on Mimi to approve or block real
releases, obtain written commercial permission before that use begins.

If you stop evaluating by the end of the 30 days, remove the evaluation
copies and any scheduled jobs. You do not need to notify us. There is no
retroactive charge for the permitted evaluation, no automatic purchase
and no automatic extension while a quote is pending.

Mimi runs 100% offline by default. Neither evaluation nor commercial use
triggers telemetry, registration or a licensing callback. Optional cloud AI
triage can send file excerpts to your chosen provider; leave it off for
air-gapped / local-only use.
See [what stays local](SECURITY.md#what-stays-local-and-what-can-leave).

## Reference prices

Commercial tiers follow powers of two, with zero per-seat fees and zero
online activation:

| Tier | Reference price | Coverage |
| --- | ---: | --- |
| Solo commercial license (`2^7`) | **$128 USD once** | Perpetual internal commercial use of the minor version line current at purchase (currently **Mimi v1.1.x**), including Super Mimi A and bug fixes for that line, by **1 individual commercial developer / solo founder**. |
| Team commercial license (`2^9`) | **$512 USD once** | Perpetual internal use of the minor version line current at purchase (currently **Mimi v1.1.x**), including Super Mimi A and bug fixes for that line, by **one organization with up to 50 engineers** at purchase. Larger organizations receive a separate quote. |
| Optional annual maintenance & rule updates (`2^10`) | **+$1,024 USD / year** | For 12 months, commercial rights to new rule updates and later v1 minor versions released during the term (v1.2.x onward for a v1.1.x purchase), plus private, asynchronous false-positive review by email. |

You can strike the maintenance line from your order. The base price and
perpetual rights to your purchased version line stay the same. For example,
a v1.1.x license on its own covers v1.1.x bug fixes; it does not include
v1.2.x or separately issued rule updates.

Team license plus annual maintenance totals **$1,536 USD** (`2^9 + 2^10`) for
the first year at standard reference prices ($1,152 USD with a Solo base
license). Before you pay, the order specifies the maintenance dates and
which upgrades and rule updates you may keep using after the term. The
signed grant records those terms. Your base license remains perpetual either way.

Resale, redistribution to customers, embedding Mimi in a paid product,
running a service for others and rights to later major versions require
separate terms.

## Ordering a commercial grant

Email **meow@supermimi.ai** (or use the direct checkout request on
https://supermimi.ai/pricing/) with your licensee or organization name,
intended internal use, tier (Solo 1 engineer, Team up to 50 engineers, or
Enterprise 50+ engineers), and whether to include maintenance. Leave out
private code, credentials and scan reports.

Online card and invoice orders are processed via Paddle.com, our Merchant of
Record. Payment takes place outside Mimi.

After payment clears, the authorized licensor (Guangzhou Gewushu Technology Co., Ltd., operating as Super Mimi under authorization from copyright holder Yunchao Ma) emails the signed PDF commercial license within 2 business days, or refunds the order in full if the requested scope cannot be accepted. Commercial use begins once you receive the signed grant. Paid orders through our Merchant of Record include a 14-day refund window (see https://supermimi.ai/terms/#refunds).

The [LICENSE](LICENSE) governs noncommercial use and evaluation.
The signed commercial agreement governs the rights it grants.
