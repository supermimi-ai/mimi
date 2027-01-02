# Commercial licensing for Mimi

**Standard internal deployment · USD (2^n pricing)**

The [Mimi Noncommercial License 1.0](LICENSE) lets you evaluate Mimi without
an account, an API key or an activation server. The source is available
for inspection.

**Standing Public Open-Source CI Grant (Section 3 of Mimi-NC-1.0):** Under
Section 3 of `Mimi-NC-1.0`, the Licensor hereby grants free permission (`$0`)
to run unmodified Mimi in public CI (such as GitHub Actions) on any public
repository distributed solely under an OSI-approved open-source license,
alongside personal projects, academic teaching, and independent security
research (even when maintainers or contributors are employed at a for-profit
organization), provided Mimi itself is not sold, hosted as a paid service,
or embedded into a commercial product. Paid commercial licensing applies only
to private / proprietary repositories and internal commercial production
pipelines after the 30-day evaluation window.

## Evaluating Mimi at a for-profit organization

You can evaluate Mimi internally on private repositories for up to **30 days**. Count from your
organization's first use for this evaluation. You can test the CLI and
Super Mimi A with an internal project or a non-blocking CI job to decide
whether to adopt them. If your team relies on Mimi to approve or block real
commercial releases, obtain written commercial permission before that use begins.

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
| Public open-source & noncommercial (`2^0 - 1`) | **$0 USD** | Public open-source repository CI, personal projects, academic & independent security research, plus 30-day internal corporate CI evaluation. |
| Solo commercial license (`2^7`) | **$128 USD once** | Perpetual internal commercial use of **Mimi v1.1.x and v1.2.x** (including in-memory `.whl`/`.tar.gz` archive scanning, Super Mimi A, and bug fixes for those lines) by **1 individual commercial developer / solo founder**. |
| Team commercial license (`2^9`) | **$512 USD once** | Perpetual internal use of **Mimi v1.1.x and v1.2.x** (including in-memory `.whl`/`.tar.gz` archive scanning, Super Mimi A, and bug fixes for those lines) by **one organization with up to 50 engineers** at purchase. Larger organizations receive a separate quote. |
| Optional annual maintenance & rule updates (`2^10`) | **+$1,024 USD / year** | For 12 months, commercial rights to continuous new rule updates and later v1 minor versions released during the term (**v1.3.x onward**), plus private, asynchronous false-positive review by email. |

You can strike the maintenance line from your order. The base price and
perpetual rights to **v1.1.x and v1.2.x** stay the same. For example,
a base license purchased today covers all v1.1.x and v1.2.x releases and bug fixes; it does not include
v1.3.x or separately issued rule packs after v1.2.x.

Team license plus annual maintenance totals **$1,536 USD** (`2^9 + 2^10`) for
the first year at standard reference prices ($1,152 USD with a Solo base
license). Before you pay, the order specifies the maintenance dates and
which upgrades and rule updates you may keep using after the term. The
signed grant records those terms. Your base license remains perpetual either way.

Resale, redistribution to customers, embedding Mimi in a paid product,
running a service for others and rights to later major versions require
separate terms.

## Ordering a commercial grant

Email **meow@supermimi.ai** (or use the one-click tier selector at
https://supermimi.ai/#request) with your tier (`Solo $128`, `Team $512`, or
`Enterprise 51+`) and whether to include optional annual maintenance
(`+$1,024/yr`). No organization name or project description is required upfront
for standard internal commercial use. Leave out private code, credentials, and
scan reports.

Online card and invoice orders are processed via Paddle.com, our Merchant of
Record. Payment takes place outside Mimi.

After payment clears, the authorized licensor (Guangzhou Gewushu Technology
Co., Ltd., operating as Super Mimi under authorization from copyright holder
Yunchao Ma) emails the signed PDF commercial license certificate within
2 business days, issued to the billing name entered at checkout (or any
licensee entity name you specify), or refunds the order in full if a
non-standard scope cannot be accepted. Commercial use begins once you receive
the signed grant. Paid orders through our Merchant of Record include a 14-day
refund window (see https://supermimi.ai/terms/#refunds).

The [LICENSE](LICENSE) governs noncommercial use and evaluation.
The signed commercial agreement governs the rights it grants.
