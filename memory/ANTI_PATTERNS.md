# Anti-Patterns

_Verified traps discovered from failed runs._

- **Gov/public-procurement tender feeds** (SAM.gov, TED, UK, CanadaBuys, AusTender, provincial Canada): saturated; top Actors <60 monthly users; buyers expect free. Killed 2026-12-27 (score 38).
- **Sanctions/OFAC, FDA warning letters, SEC Form D/EDGAR, ATS hiring-signal feeds**: 3-8 competitors each, mostly 0-25 monthly users. Don't build without a verified broken/overpriced leader.
- **llms.txt / AI-crawler robots audits**: Ahrefs May 2026 — 97% of llms.txt files get zero requests; 7+ Actors, ~0-2 monthly users.
- **Apollo-style / login-walled sources**: Apify removed Apollo Actors 2025-09-22. Avoid cookie/login-based targets.
- **Process**: supply-side Store scans without dated buyer-request quotes score <45. Find demand first.
- **Saturated PPE categories (scan 2026-12-27)**: Google Maps leads/emails, Zillow, Trustpilot, Indeed, Shopify store leads — 8-10 PPE rivals each at $0.05-5/1k, leaders rated 4.6+. Low ratings seen are n<10 (noise) — not a documented flaw. Don't re-scan without issue-tab evidence.
- **Process**: HN Algolia `apify OR n8n scraper OR "scrape" API` query returns 0 hits (OR syntax unsupported); broad "scraper" comment sweep is noise.
