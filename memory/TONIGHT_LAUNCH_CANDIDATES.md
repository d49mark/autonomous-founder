# Launch candidates, 2027-01-01

**No winners.** `skeptic-grader` scored all four below 55 (kill). No candidate has a dated buyer quote. The contracts below are records of the only tests worth considering, not approvals.

| Rank | Candidate | Score | Days to first rupee | P(Rs 40k+/mo in 6 mo) | Verdict |
|---|---|---|---|---|---|
| 1 | C1 Shopify agency auditor | 47 | 17-60, maybe never | 4% | KILL |
| 2 | C2 Stripe watchdog | 38 | 30-75 | 3% | KILL |
| 3 | C3 Forge replacement | 34 (hard-kill FAIL) | 45-90 | 2% | KILL |
| 4 | C4 Delisted Shopify clone | 27 (hard-kill FAIL) | 45-90 | 1% | KILL |

Days and confidence are grader judgment, not data.

## BUILD_CONTRACT: Lane A

```yaml
slug: scripttag-agency-report
status: UNVALIDATED_DEMAND_TEST   # score 47, investor override required
vehicle: cloudflare-micro-saas
route:
  landing: GET /
  scan: POST /api/scan            # body: up to 50 domains
  checkout: GET /buy?scan_id=
  webhook: POST /api/dodo/webhook
  report: GET /r/{unguessable_token}
flow:                             # one paste, no account, no other fields
  - paste 10-50 store domains
  - free: per-store count of storefront-visible script-tag and unknown-domain findings
  - pay $99 once on Dodo hosted checkout
  - webhook unlocks white-label PDF/print view of all findings
billing:
  provider: Dodo Payments
  product: one-time USD 99
  unlock: verified webhook signature only
  no_subscription: true           # value expires with the 2027-03-01 cutoff
mvp_48h:
  include:
    - public storefront HTML fetch of homepage plus one product page
    - script-tag loader (asyncLoad) parsing and domain-to-app map
    - per-scan caps and rate limit; allow only public hostnames (SSRF guard)
    - automated refund/contact line
  exclude: [dead-app claims that cannot be detected, weekly alerts, accounts, admin API]
  required_disclaimer: "Reads public storefront HTML only. Admin-side tags are not visible. No finding does not mean safe."
first_2h_gate: fetch 20 real storefronts from a Worker; abort if bot protection blocks more than 2
day1_distribution:                # zero ads, no promotional posting
  - landing page targeting "bulk Shopify script tag audit for agencies"
  - submit sitemap to Google Search Console and Bing Webmaster Tools
  - publish one methodology page with limitations
  note: search indexing takes days to weeks; expect very little traffic before 2027-03-01
stop_rule: no paid report by 2027-01-15, delete it
math: {rs25k_month: "3 new reports/mo", rs80k_month: "10 new reports/mo"}
prerequisites: [Dodo account verified, payout bank matched, confirm INR/bank payout support]
```

## BUILD_CONTRACT: Lane B

```yaml
slug: forge-cql-search
status: BLOCKED_DO_NOT_BUILD      # gate already failed
vehicle: atlassian-forge
target: "CQL Search (StreamlineSoft), 948 installs, Connect, last release 2024-07-11, $0 at 10 users"
why_blocked:
  - Forge app "CQL Search for Confluence" (Upgrade Solutions) already covers search page and macro
  - Capable offers a macro migrator; other Forge search macros exist
  - 5 reviews, newest 2022-02; no migration request found
flow: install from Marketplace; open search page; no external egress
billing: Atlassian paymentViaAtlassian
mvp_48h: CQL search page, results macro, saved queries, CSV export, zero egress
day1_distribution: Marketplace listing only (review takes days to weeks)
reopen_only_if: a dated admin request shows the existing Forge options fail them
```

## Evidence

- Script tags stop 2027-03-01: https://shopify.dev/changelog/posts/online-store-script-tags-deprecation
- Token delisting 2027-01-01: https://shopify.dev/docs/apps/build/authentication-authorization/migrate-to-expiring-offline-access-tokens
- Script-tag scanners: https://apify.com/donrulezz/shopify-script-tag-scanner , https://apify.com/godparticle/shopify-sunset-lead-finder , https://github.com/Liebreich-Software/shopify-scripttag-rescue
- Monitors: https://apps.shopify.com/revenue-shield , https://apps.shopify.com/bloodhound
- Stripe: https://docs.stripe.com/health-alerts , https://www.driftcheck.io/
- Atlassian sweep via marketplace.atlassian.com/rest/2: 433 paid apps with 500+ installs, 2 flagged Connect (flag misses Connect-on-Forge hybrids)
- CQL replacement: https://marketplace.atlassian.com/apps/1117386831/cql-search-for-confluence , https://www.gocapable.com/migrator/streamlinesoft-cql-search
- Delisted apps: https://heyapps.dev/apps/delisted (5,782 delisted, 2,611 recovered)
