# Anti-Patterns

_Verified traps discovered from failed runs._

- **Gov/public-procurement tender feeds** (SAM.gov, TED, UK, CanadaBuys, AusTender, provincial Canada): saturated; top Actors <60 monthly users; buyers expect free. Killed 2026-12-27 (score 38).
- **Sanctions/OFAC, FDA warning letters, SEC Form D/EDGAR, ATS hiring-signal feeds**: 3-8 competitors each, mostly 0-25 monthly users. Don't build without a verified broken/overpriced leader.
- **llms.txt / AI-crawler robots audits**: Ahrefs May 2026 — 97% of llms.txt files get zero requests; 7+ Actors, ~0-2 monthly users.
- **Apollo-style / login-walled sources**: Apify removed Apollo Actors 2025-09-22. Avoid cookie/login-based targets.
- **Process**: supply-side Store scans without dated buyer-request quotes score <45. Find demand first.
- **Saturated PPE categories (scan 2026-12-27)**: Google Maps leads/emails, Zillow, Trustpilot, Indeed, Shopify store leads — 8-10 PPE rivals each at $0.05-5/1k, leaders rated 4.6+. Low ratings seen are n<10 (noise) — not a documented flaw. Don't re-scan without issue-tab evidence.
- **Process**: HN Algolia `apify OR n8n scraper OR "scrape" API` query returns 0 hits (OR syntax unsupported); broad "scraper" comment sweep is noise.
- **Amazon reviews (scan 2026-12-27)**: leaders rated ~3.0 (n=47) only because Amazon login-gates reviews on amazon.com since 2026-10-25; fix requires login/cookies. Not a buildable gap. Yelp (DataDome) likewise excluded. G2/Glassdoor/Crunchbase/Walmart/Redfin: 5+ PPE rivals, ratings 4+, no gap.
- **Process**: HN Algolia works only with single-term queries (not OR); the 90-day window for apify/n8n/MCP scraper terms yields job-seeker posts, not buyer requests. Reddit `site:` searches via firecrawl return empty.
- **Process (2026-12-27 run 4)**: HN generic phrase queries ("is there a tool", "wish there was") and firecrawl web search with Reddit keywords yield noise/listicles; Reddit dated queries return empty. Next time: query specific incumbent names (e.g. a named Chrome/Shopify/GitHub Action tool + "stopped working") or scrape GitHub Issues of a named paid tool, not generic phrases.
- **GitHub high-reaction feature-gap issues (2026-12-27, Channel A)**: reactions are fans, not buyers. Notion guest-MCP block (#227, 103 reactions) has a free extension + free PAT workaround -> score 53. Require a quote from someone paying/asking for a paid tool. Plain keyword search of `api.github.com/search/issues` returns noise dominated by anthropics/claude-code and openai/codex repos; exclude them and target a named paid product's repo.
- **Session/cookie-scraping extensions on undocumented endpoints (Notion etc.)**: ToS + breakage risk; skip.
- **VS Code low-rated big-install extensions (Channel B, 2026-12-27)**: Thunder Client (7.8M installs, 2.33★) has fresh dated forced-login backlash, but free 4.9★ rivals (REST Client 7.9M, Bruno, httpyac) already serve it; angry free users != buyers; license-key gating in extensions is bypassable. Score 52. Don't build HTTP-client/dev-tool extensions without a quote from a payer.
- **WordPress/Woo plugin API (2026-12-27)**: all <75%-rated high-install Woo plugins are official Automattic/Stripe/PayPal/Square free plugins (no gap). Process: curl needs `-g` for `request[...]` URLs. Don't rescan.
