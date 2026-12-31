# DryRestorians — Record Register (formerly DryBeacon, then DryFlare)

A dated log of every step. Newest entries at the bottom of each build. Status: Done / In progress / Planned.

| # | Date | Build | Step | Status | Notes |
| --- | --- | --- | --- | --- | --- |
| 1 | 2026-11-16 | Plan | Nationwide build plan written and revised | Done | Toll-free number, all states and cities with demand, Cloudflare free plan |
| 2 | 2026-11-18 | 1 | Read site criteria and blog criteria docs | Done | Rules applied to all pages |
| 3 | 2026-11-18 | 1 | Checked brand domains in the .com registry (RDAP) | Done | Free: drybeacon, ameridrypros, dryrevive, waterlosspros and others |
| 4 | 2026-11-18 | 1 | Owner decisions recorded | Done | DryBeacon; own-business routing; 24/7; 10+ years; owner Anjam Javed; toll-free 1-800-555-0199 |
| 5 | 2026-11-18 | 1 | GitHub repo connected | Done | github.com/bobee1/WaterDamageUSA (was empty) |
| 6 | 2026-11-18 | 1 | Pexels photos downloaded and converted to WebP | Done | IDs 28447774, 30499666, 15206136, 18302377; 800 px + full size; all under 200 KB |
| 7 | 2026-11-18 | 1 | Site generator, design system, layout, schema | Done | `build.py`, `src/css/site.css`, `src/static/` |
| 8 | 2026-11-18 | 1 | Trust and legal pages written | Done | About, Contact, Privacy, Terms, Disclaimer, Editorial policy, Accessibility, 404 |
| 9 | 2026-11-18 | 1 | Contact form endpoint | Done | `functions/api/lead.js` (Resend; needs env vars) |
| 10 | 2026-11-18 | 1 | Audit script + run | Done | 0 issues; home page `/` pending (Build 3) |
| 11 | 2026-11-18 | 1 | Responsive check 360/768/1280 | Done | No horizontal scroll, no console errors |
| 12 | 2026-11-18 | 1 | Committed and pushed to GitHub | Done | Branch `main` |
| 13 | 2026-11-18 | 1b | Logo designed: drop + beacon light + signal arcs; Inter Display ExtraBold wordmark outlined | Done | 8 SVGs in `src/static/img/brand/`, built by `scripts/make_logo.py` |
| 14 | 2026-11-18 | 1b | Favicon, app icons, social image regenerated from the logo | Done | `scripts/make_brand_png.py` |
| 15 | 2026-11-18 | 1b | Design tokens: site CSS variables renamed to match the design system | Done | One source of truth for colors, radius, shadow, font |
| 16 | 2026-11-18 | 1b | Contrast fixes: focus ring (dark blue on light grounds), form borders #73859a | Done | Both now pass 3:1 |
| 17 | 2026-11-18 | 1b | DryBeacon Design System artifact published | Done | Tokens, brand book, logos, 9 components, cover |
| 18 | 2026-11-18 | 1c | Palette changed to Graphite + Signal Orange (owner chose B of 4 options) | Done | Navy/amber looked like the owner's city sites; tokens renamed by role (brand-dark, brand-accent, tint) |
| 19 | 2026-11-18 | 1c | Logo, favicon, icons, social image recolored; contrast re-checked | Done | All text pairs at least 4.5:1; borders and focus at least 3:1 |
| 20 | 2026-11-19 | 2 | Semrush: 60 service keywords (volume, CPC, intent, KD) | Done | `research/01-service-keywords.csv` |
| 21 | 2026-11-19 | 2 | Semrush: 100 city terms, 11 state terms, Denver/Frisco/Gilbert clusters | Done | `research/02-city-demand.csv`, `03-state-and-cluster.csv` |
| 22 | 2026-11-19 | 2 | Semrush: question keywords for guides | Done | `research/04-guide-keywords.csv` |
| 23 | 2026-11-19 | 2 | SERP and competitor analysis (3 SERPs, 2 domains' top pages) | Done | `research/05-competitors.csv` |
| 24 | 2026-11-19 | 2 | Site plan written for owner approval | Done | Claude doc "DryBeacon Site Plan — Build 2 Keyword Research" |
| 25 | 2026-11-19 | 3 | Owner approved the Build 2 plan | Done | "Build 3" go-ahead; no doc comments or edits |
| 26 | 2026-11-19 | 3 | Semrush top-10 SERPs for 10 service keywords | Done | Burst pipe SERP is plumber/DIY intent, so the page targets "burst pipe water damage" + "frozen pipe burst" |
| 27 | 2026-11-19 | 3 | Competitor benchmarks (SERVPRO ~240 words, BELFOR ~600, 1-800 Water Damage ~1,400) | Done | Term gaps: IICRC categories/classes, equipment, insurance, DIY vs pro |
| 28 | 2026-11-19 | 3 | Primary sources verified | Done | EPA (mold, flood cleanup), FEMA/FloodSmart, American Red Cross (frozen pipes), ANSI/IICRC S500 by name |
| 29 | 2026-11-19 | 3 | 6 more Pexels photos converted to WebP; 2 SVG illustrations | Done | Drying setup diagram; water categories diagram |
| 30 | 2026-11-19 | 3 | Generator: service registry, cards, CTA boxes, FAQ + Service + business schema, sources, footer services | Done | `src/services.json`, `build.py` |
| 31 | 2026-11-19 | 3 | Home page (1,506 words), services hub, 10 service pages (1,040–1,343 words) | Done | Keyword map from the approved plan |
| 32 | 2026-11-19 | 3 | Audit 0 issues; readability FK 5.7–8.2 on money pages; no repeated paragraphs; responsive 360/768/1280 clean | Done | `scripts/audit.py`, `scripts/readability.py` |
| 33 | 2026-11-19 | 4 | STATUS.md restructured: Builds 1–3 moved to Previous | Done | Owner asked whether records are kept up to date |
| 34 | 2026-11-19 | 4 | Census ACS 2020–2024 state housing data + top 12 places per state | Done | Census Reporter API via browser (api.census.gov now needs a key); `research/06-state-data.json` |
| 35 | 2026-11-19 | 4 | OpenFEMA major disaster declarations 2000–2026 by state and type | Done | 1,645 declarations; water-related subset per state |
| 36 | 2026-11-19 | 4 | State insurance regulators, contractor boards, mold licensing states | Done | NAIC directory blocked by bot check; used agency sites, CT Corporation contractor chart and searches |
| 37 | 2026-11-19 | 4 | Generator `states.py`, CSS for state cards and pills, audit type `state` | Done | |
| 38 | 2026-11-19 | 4 | 51 hand-written state content files + `/locations/` hub | Done | Verified local events only; no invented statutes |
| 39 | 2026-11-19 | 4 | Local notes and "near you" links on 10 service pages; state links on home, menu, footer | Done | Each state has 3+ in-text inbound links |
| 40 | 2026-11-19 | 4 | Audit 0 issues; readability ≤ 9; uniqueness 71–79% (rule ≥ 60%); responsive clean | Done | New `scripts/uniqueness.py` |
| 41 | 2026-11-19 | 5 | Semrush questions + top-8 SERPs for 10 guide keywords | Done | ~4,100 API units; `research/07-guide-briefs.csv` |
| 42 | 2026-11-19 | 5 | Primary sources gathered (NAIC, FloodSmart, CDC, EPA lead/mold/flood, Red Cross, A. O. Smith) | Done | Competitor pages blocked from fetch; lengths set from Build 3 benchmarks |
| 43 | 2026-11-19 | 5 | Generator: `blog.py` (post layout, cards, author box, BlogPosting, glossary, auto-links) | Done | |
| 44 | 2026-11-19 | 5 | 10 guides written (1,230–1,642 words, FK 5.0–7.2) + guides hub | Done | No prices published (approved plan) |
| 45 | 2026-11-19 | 5 | 10 branded 1200×630 featured images (WebP + JPG) | Done | `scripts/make_post_images.py` |
| 46 | 2026-11-19 | 5 | Glossary: 55 terms, DefinedTermSet, auto-links (max 4 per page) | Done | |
| 47 | 2026-11-19 | 5 | Helpful guides on 10 service pages; home page guide links | Done | Every guide has 4+ in-text inbound links |
| 48 | 2026-11-19 | 5 | Audit 0 issues (84 pages); readability, duplicates, responsive clean | Done | |
| 49 | 2026-11-19 | 6 | Semrush: 80 more city keywords (820 units) | Done | `research/08-city-demand-batch2.csv` |
| 50 | 2026-11-19 | 6 | Top 50 metros ranked by searches × CPC; suburbs held for Build 7 | Done | Dallas, Austin and LA lead |
| 51 | 2026-11-19 | 6 | Census ACS housing data for 50 principal cities | Done | `research/09-metro-acs.json` |
| 52 | 2026-11-19 | 6 | Generator `metros.py`; metro metadata (county, ZIPs, neighborhoods, nearby) | Done | `src/metros/meta.json` |
| 53 | 2026-11-19 | 6 | 50 hand-written metro content files | Done | Verified local events only |
| 54 | 2026-11-19 | 6 | State pages, Locations hub, guides and storm page link to metros | Done | |
| 55 | 2026-11-19 | 6 | Audit 0 issues (134 pages); FK ≤ 9; uniqueness 75–80%; responsive clean | Done | |
| 56 | 2026-11-19 | Deploy | `_headers`: noindex on *.pages.dev; deployment settings recorded | Done | Owner chose to create the Pages project himself |
| 57 | 2026-11-19 | Deploy | Live on drybeacon.pages.dev; 133/133 URLs 200; headers verified; fixed duplicate Cache-Control on assets | Done | Auto-redeploy on push confirmed |
| 58 | 2026-11-19 | Fix | Layout fix: content aligned with header; desktop 2-column (content + sticky sidebar: call card, services, locations, popular guides); single column ≤1024px; checks read the content column only | Done | Owner reported left-aligned content |
| 59 | 2026-11-19 | Rename | Brand renamed DryBeacon → DryFlare (another nationwide water damage site uses DryBeacon on drybeacon.us). dryflare.com unregistered per Verisign RDAP; no water damage business found using the name. Text, schema, canonical domain, logo SVGs, icons, social image and 10 guide images regenerated; drop + light mark kept | Done | Cloudflare project stays `drybeacon` (preview URL only) |
| 60 | 2026-11-19 | 7.1 | City list for Build 7: 100 cities ranked by value score (searches × CPC) from Semrush research; Vancouver WA (built) and Palm Beach (ambiguous) dropped; split into 4 parts of 25 | Done | Runs alongside the owner's single-city sites |
| 61 | 2026-11-19 | 7.1 | Part 1 data: Census ACS 2020–2024 5-yr for 25 places (method re-verified against Fort Myers); sample ZIPs checked against a ZIP lookup (Frisco 75033/75036 newer than the lookup's data) | Done | `research/09-metro-acs.json`, `src/metros/meta.json` |
| 62 | 2026-11-19 | 7.1 | Part 1 pages: Frisco, Plano, Fort Collins, Tacoma, Bellevue, Everett, Mesa, Gilbert, Chandler, Scottsdale, Irvine, Anaheim, Long Beach, Sarasota, Miami, Wichita, Tulsa, Baltimore, Greensboro, Columbia, Grand Rapids, Knoxville, Lexington, Reno, Provo — hand-written local copy with verified local events (1997 Spring Creek flood, Milton 2024, Irma/Brickell, 2015 Columbia flood, 2013 Grand River crest, 1984 Tulsa flood, 1997 Truckee flood, Baltimore DPW backup program, etc.) | Done | 874–932 words each |
| 63 | 2026-11-19 | 7.1 | Linking: suburbs carry a `metro` field and their hub lists them (Dallas → Frisco, Plano; Phoenix → 4; Seattle → 3; LA → 3); nearby links made two-way; every new page has 3–6 in-text inbound links | Done | |
| 64 | 2026-11-19 | 7.1 | Checks: audit 0 issues (159 pages); FK 6.2–8.4; uniqueness ≥ 75.2% (avg 77.3%); JSON-LD valid; no overflow at 1440/1024/768/360; pages ≤ 38 KB | Done | |
| 65 | 2026-11-19 | Deploy | New Cloudflare Pages project `dryflare`; live at dryflare.pages.dev; Part 1 pages, sitemap (158 URLs) and noindex header verified there | Done | Old `drybeacon` project can be deleted |
| 66 | 2026-11-19 | Photos | Owner rule: do not repeat photos. 230 Pexels photos sourced (found via Pexels search pages, reviewed on contact sheets, off-topic and foreign-landmark shots dropped), converted to 800px WebP (≤ 168 KB), each with its own accurate alt text (`src/photos.json`, `research/10-photo-pool.txt`). Every state and city page (126) now has its own photo matched to its main risk; location-specific shots (Houston, Savannah, Wabasha MN, North Texas, North Carolina, Pennsylvania, Florida) only on matching pages. Repeats on home, about, contact, water extraction and flood pages replaced. 104 photos held for Parts 2–4 | Done | Blog cards keep each guide's own branded graphic (not a photo) |
| 67 | 2026-11-19 | Photos | Audit rule added: build fails if any photo (full or 800px version) appears on more than one page | Done | `scripts/audit.py` |
| 68 | 2026-11-19 | 7.2 | Part 2 pages: Fresno, Naperville, Joliet, Daytona Beach, Clearwater, Louisville, Des Moines, Albuquerque, Boulder, Castle Rock, Cape Coral, Naples, Akron, Baton Rouge, New Orleans, Arlington, Boca Raton, Ann Arbor, Richmond, Missoula, Ogden, Madison, Lakeland, Springfield, Albany; ACS data and ZIPs checked; unverified claims cut (Castle Rock "fastest-growing", Cape Coral wind speed, Richmond floodwall date) | Done | 834–891 words each |
| 69 | 2026-11-19 | 7.2 | Linking: 8 suburbs attached to hubs (Chicago, Tampa, Denver, Fort Myers, Dallas, Salt Lake City); every new page has 3+ in-text inbound links | Done | |
| 70 | 2026-11-19 | Photos | 15 more Pexels photos added (3 failed downloads dropped); Part 2 pages each get their own photo; near-duplicates from the same shoot swapped after visual review; repair-photo captions rewritten for basement pages | Done | 245 in library, 89 unused |
| 71 | 2026-11-19 | 7.2 | Checks: audit 0 issues (184 pages); FK ≤ 8.7; uniqueness ≥ 74.4% (avg 77.1%); JSON-LD valid; no overflow at 4 widths; pages ≤ 39 KB | Done | |
| 72 | 2026-11-19 | 7.3 | Part 3 pages: Durham, Augusta, Rochester, Birmingham, Riverside, Spokane, Savannah, Rapid City, Lakewood, Bakersfield, Allentown, Harrisburg, Wilmington, Tallahassee, Syracuse, Santa Ana, Salem, Port St. Lucie, Overland Park, Oakland, Melbourne, Honolulu, Henderson, Flagstaff, Detroit; Census ACS 2020–2024 and ZIPs checked (Flagstaff 86005 dropped); key events fact-checked, Savannah Debby rainfall corrected | Done | 817–917 words each; Mobile AL skipped (ambiguous keyword) |
| 73 | 2026-11-19 | 7.3 | Linking: 5 suburbs attached to hubs; Honolulu linked from ceiling and burst pipe service pages; Tallahassee added to Jacksonville's nearby list; every new page has 3+ in-text inbound links | Done | |
| 74 | 2026-11-19 | Photos | 12 Pexels photos added (257 in library); each Part 3 page has its own photo; look-alike shots from the same shoot swapped after visual review | Done | |
| 75 | 2026-11-19 | 7.3 | Checks: audit 0 issues (209 pages); FK ≤ 8.8; uniqueness ≥ 74.4%; JSON-LD valid; no overflow at 4 widths; pages ≤ 38 KB | Done | |
| 76 | 2026-11-19 | 7.4 | Part 4 pages: Chesapeake, Buffalo, Fort Wayne, Oklahoma City, Providence, Parker, Hartford, Aurora, Huntsville, Worcester, Stamford, St. Petersburg, Pensacola, Olympia, Little Rock, Kansas City KS, Jersey City, Fargo, El Paso, Chattanooga, Winston-Salem, Toledo, Stockton, Sioux Falls, Portland ME; Census ACS 2020–2024 and all 75 ZIPs checked; key events fact-checked (Portland tide, Pensacola 2014 rain, Fort Wayne 1982); El Paso freeze wording corrected | Done | 845–890 words each |
| 77 | 2026-11-19 | 7.4 | Linking: 7 suburbs attached to hubs; every new page has 3+ in-text inbound links | Done | |
| 78 | 2026-11-19 | Photos | 20 Pexels photos added (277 in library); each Part 4 page has its own photo; look-alikes swapped after visual review | Done | |
| 79 | 2026-11-19 | 7.4 | Checks: audit 0 issues (234 pages); FK ≤ 8.6; uniqueness ≥ 73.1%; JSON-LD valid; no overflow at 4 widths; pages ≤ 38 KB | Done | Build 7 complete: 100 city pages |
| 80 | 2026-11-19 | Audit | Full-site audit of 239 pages; new `scripts/siteaudit.py`; no broken links, duplicate metadata, orphans or sitemap gaps found | Done | |
| 81 | 2026-11-19 | Audit | Hidden photo repeats fixed: 7 city pages shared pixel-identical photos with core pages; NC and MD used color/B&W copies of one shot; audit now compares image content | Done | `imagehash` needed for the check |
| 82 | 2026-11-19 | Audit | Footer call button contrast fixed; Lighthouse mobile 100 on all four categories (home, city, guide) | Done | |
| 83 | 2026-11-19 | Audit | Topical links: every city and state page links 2–3 matched guides; guides link to service pages; sidebar guides updated | Done | |
| 84 | 2026-11-19 | Guides | 5 new guides: frozen pipes, basement floods, mold after water damage, condo insurance, signs of water damage in walls | Done | 15 guides total |
| 85 | 2026-12-11 | Launch | Site live on owner's domain dryrestorians.us; brand renamed DryFlare → DryRestorians everywhere (text, titles, schema, canonicals, sitemap, robots, logos, icons, social and guide images); search engines may now index the live domain | Done | Only *.pages.dev keeps `X-Robots-Tag: noindex` (duplicate-copy guard) |
| 86 | 2026-12-11 | Research | Semrush keyword tree: 21 services → 93 sub-services → 239 micro-services (353 nodes, 64 HVAC), US volume/KD/CPC from Keyword Magic + Keyword Overview bulk | Done | Workbook `Water-Damage-Services-Semrush-Keyword-Tree.xlsx` (delivered to owner) |
| 87 | 2026-12-11 | Research | Census place list: 8,521 places with 5,000+ people (4,935 incorporated, 1,587 towns/townships, 1,999 CDPs) compared across 2020 Census, estimates base, V2024, V2025 and ACS 2020–2024 | Done | Claude Sheet "US cities 5,000+ population comparison" |
| 88 | — | Launch | Real toll-free number; business email + Resend key | Waiting | Owner: phone and email on hold (GSC, Bing and GA4 done, see #99) |
| 89 | 2026-12-11 | Plan | Coverage plan: every node of the keyword tree (21 services, 93 sub-services, 239 micro-services) gets its own page; ~343 new pages. Build 8 = 11 missing services + HVAC sub-services | Approved in principle | City format still open (data-driven pages under 50K? county pages vs individual small-town pages) |
| 90 | 2026-12-11 | Rule | Owner rule: any search counts as valid demand, even 1 or a Semrush "0" (no data ≠ no demand). No volume cut-off for pages | Standing | |
| 92 | 2026-12-11 | Rule | Owner rule: site covers water damage only. HVAC only where water damage is involved: 16 HVAC water-damage service pages (AC/air handler/mini-split/heat pump/boiler/radiator/baseboard/radiant/furnace leaks, flooded furnace/ductwork/AC/heat pump, water in ductwork, mold in air ducts); ~8 DIY HVAC questions become prevention guides linking to them; HVAC repair/maintenance terms (condensate pump, float switch, coils, duct cleaning, UV light, ERV, etc.) get no service pages, only water-damage mentions | Standing | Same filter applies to other non-water-damage terms in the tree |
| 93 | 2026-12-11 | Plan | Scope pass on all 353 nodes: 122 new service pages, 143 new guides, 23 already built, 65 out of scope (no page; water-damage mention only). Build 8 = 11 missing main services + 16 HVAC water-damage pages (27); Builds 9–12 services, 13–18 guides | Awaiting approval | `research/11-page-plan.csv`; Claude Sheet "DryRestorians page plan" |
| 94 | 2026-12-11 | Review | Pre-Build 8 review: keyword ownership fixed on 6 titles/H1s; plan #127 folded into the existing ceiling page; readability back ≤ 9 on 13 pages; `?v=2` on re-made images; live checks, Lighthouse 99–100, no overflow at 4 widths | Done | www → apex 301 added by owner in Cloudflare; verified |
| 95 | 2026-12-11 | 8.1 | Build 8 Part 1 (owner: batches of 5): emergency water damage services, water leak detection, appliance leak water damage, flooded basement & crawl space, HVAC water damage. 1,800–2,700 words each (body+FAQ ≥ top competitor: Paul Davis ~1,500, PuroClean ~2,300, ServiceMaster ~950, SERVPRO ~300, Restoration 1 ~650); 7 FAQs, Service+FAQ schema, sources checked | Done | Semrush API account disabled; used validated keyword workbook + web search for competitors |
| 96 | 2026-12-11 | 8.1 | Internal links: services.json (15 services, footer/sidebar/hub grid), services hub "which service" table, 10 service pages + 9 guides link in-text to the new pages; 189 city/state problem-table rows repointed to the matching new page (basement 119, leak detection 31, appliance 26, HVAC 13) | Done | |
| 97 | 2026-12-11 | 8.1 | Audit service-page word cap raised 1,700 → 2,800 (owner rule: not thinner than top competitor) | Superseded by #98 | |
| 98 | 2026-12-11 | Rule | Owner rule: word count is set per page from the related (semantic) terms the topic needs and the top competitors' word counts, so it differs page to page. Each page carries an `seo` block (primary keyword, competitor checked, competitor words, related terms); audit fails if body + FAQ is below the competitor or a term is missing. Fixed ranges are now only a sanity band | Standing | Applied to the 5 Build 8.1 pages: all above competitor, terms 14/14–15/15 |
| 99 | 2026-12-14 | Launch | Owner: GSC verified, sitemap submitted (243 pages discovered), Bing Webmaster added. GA4 (G-Y1KJ1JGXR1) on every page via /js/ga.js: runs only on dryrestorians.us, loads after page load; events click_to_call (tel: links) and generate_lead (form sent). CSP opened for googletagmanager / google-analytics; privacy policy updated (effective Dec 14, 2026) | Done | Mark click_to_call and generate_lead as key events in GA4 |
| 100 | 2026-12-23 | Audit | Semrush Site Audit via MCP (project 32476991, mobile, 247 pages): Health 95%. Fixed: 217 invalid LocalBusiness items (no address; type removed, phone/offers moved to Organization, Service provider → Organization); 486 unminified JS (esbuild in build); 15 broken external links (6 sources replaced with checked pages; Cape Coral canal figure aligned to city source); llms.txt added. Not changed: 234 external 403s (gov sites block bots) | Done | Final crawl: Health 100%, AI Search Health 100%, 0 errors, 0 warnings. JS URLs now versioned by content hash. TDI link kept (500 to bots only). Owner: enable HSTS on www in Cloudflare |
| 101 | 2026-12-31 | 8.2 | Page 1 of 5: /services/contents-restoration/ (#265, "contents restoration" 590/mo KD 14). 1,825 words vs competitor 850, terms 16/16, 5 checked sources, 2 new Pexels photos (7203848, 7203964), linked from 6 service pages, 2 guides, hub table and services list. Built one page at a time without Semrush (owner) | Done | Next: page 2, odor removal (#276) |
| 102 | 2026-12-31 | 8.2 | Page 2 of 5: /services/water-damage-odor-removal/ (#276, "water damage smell" 50/mo KD 2), hub of the odor cluster. 1,984 words vs competitor 800, terms 21/21, 5 checked sources (EPA x3, OSHA, PHMSA), 2 new Pexels photos (4114712, 12081797), linked from 7 service pages, 2 guides, hub table and services list | Done | Next: page 3, fire sprinkler water damage (#299) |
| 103 | 2026-12-31 | 8.2 | Page 3 of 5: /services/fire-sprinkler-water-damage/ (#299, "fire sprinkler water damage" 50/mo KD 4), hub of the sprinkler cluster. 1,970 words vs competitor 1,200, terms 21/21, 5 checked sources, 2 new Pexels photos (12045663, 41519141), linked from emergency, commercial, ceiling, condo guide, hub table and services list. Audit home sanity band widened to 2,600 (grid of all service cards) | Done | Next: page 4, special property types hub (#315) |
| 104 | 2026-12-31 | 8.2 | Page 4 of 5: /services/condo-apartment-mobile-home-water-damage/ (#315, hub; primary "water damage in condos, apartments and mobile homes"). 2,375 words vs deepest competitor 2,300, terms 23/23, 4 checked sources (WA OIC, MN DLI, AccuServe, ND historic guide), 2 new Pexels photos (5403840, 29239244), linked from 4 service pages and 2 guides, hub table, services list; 49 problem rows repointed | Done | Next: page 5, insurance claims (#328) |
| 105 | 2026-12-31 | 8.2 | Page 5 of 5: /services/water-damage-insurance-claims/ (#328, "water damage insurance claim" 720/mo KD 53). 2,135 words vs competitor 2,000, terms 24/24, 5 checked sources (III, WA OIC, Maine BOI, NAIC, FEMA), 2 new Pexels photos (7735634, 7731328), linked from 12 service-page insurance sections, 3 insurance guides, hub table, services list. Full-site overflow check clean. Build 8 Part 2 complete | Done | Next: Build 8 Part 3 (#340, #222, #242, #230, #249) |
| 91 | 2026-12-11 | Rule | Owner rule: near-duplicate terms are handled in content clusters (service hub → sub-service → micro-service), not merged. Each page owns one distinct primary keyword and angle; related terms link to it rather than target it | Standing | |

## Image register
| File | Source | Used on |
| --- | --- | --- |
| flooded-home-yard-after-heavy-rain(.webp, -800) | Pexels photo 28447774 | About hero |
| flooded-room-standing-water(.webp, -800) | Pexels photo 18302377 | Contact hero |
| leaking-pipe-dripping-water(.webp, -800) | Pexels photo 15206136 | About (figure) |
| collapsed-ceiling-after-water-leak(.webp, -800) | Pexels photo 30499666 | Ceiling water damage page |
| flooded-neighborhood-flood-barrier(.webp, -800) | Pexels photo 28447806 | Home hero, flood page |
| floodwater-inside-building-stairs(.webp, -800) | Pexels photo 7924140 | Flood damage restoration hero |
| drywall-repair-after-water-damage(.webp, -800) | Pexels photo 6474308 | Water damage repair |
| mold-spots-on-wall-after-leak(.webp, -800) | Pexels photo 18063447 | Mold remediation |
| storm-damaged-roof-and-window(.webp, -800) | Pexels photo 36237047 | Storm damage restoration |
| commercial-office-floor(.webp, -800) | Pexels photo 5483233 | Commercial water damage |
| Inline SVG: drying setup, water categories | Original illustrations | Water mitigation, sewage cleanup |
| blog/*.webp, blog/*.jpg (10 guides) | Original branded graphics | Guide featured images and social cards |
| water-on-entryway-floor-beside-bucket(.webp, -800) | Pexels photo 18108043 | Emergency water damage services |
| thermal-imaging-tablet-screen(.webp, -800) | Pexels photo 7859787 | Water leak detection (hero) |
| household-water-meters-on-pipes(.webp, -800) | Pexels photo 4494656 | Water leak detection (meter test) |
| laundry-room-washer-dryer-water-heater(.webp, -800) | Pexels photo 28479466 | Appliance leak water damage |
| unfinished-basement-concrete-floor-stairs(.webp, -800) | Pexels photo 40440109 | Flooded basement & crawl space |
| basement-furnace-ductwork-water-heater(.webp, -800) | Pexels photo 41329784 | HVAC water damage (hero) |
| wall-mounted-mini-split-air-conditioner(.webp, -800) | Pexels photo 38788452 | HVAC water damage (mini-split) |
| wrapping-dishes-in-moving-box(.webp, -800) | Pexels photo 7203848 | Contents restoration (hero) |
| labeling-packed-moving-boxes(.webp, -800) | Pexels photo 7203964 | Contents restoration (inventory) |
| man-holding-nose-at-bad-smell-indoors(.webp, -800) | Pexels photo 4114712 | Water damage odor removal (hero) |
| blistered-peeling-paint-on-damp-wall(.webp, -800) | Pexels photo 12081797 | Water damage odor removal (hidden moisture) |
| fire-sprinkler-riser-control-valve-gauges(.webp, -800) | Pexels photo 12045663 | Fire sprinkler water damage (hero) |
| red-fire-sprinkler-alarm-bell-on-wall(.webp, -800) | Pexels photo 41519141 | Fire sprinkler water damage (alarm bell) |
| condo-apartment-building-with-balconies(.webp, -800) | Pexels photo 5403840 | Condos, apartments & mobile homes (hero) |
| mobile-home-with-skirting-and-wooden-steps(.webp, -800) | Pexels photo 29239244 | Condos, apartments & mobile homes (mobile homes) |
| home-insurance-policy-form-and-pen-on-desk(.webp, -800) | Pexels photo 7735634 | Insurance claim help (hero) |
| reviewing-insurance-paperwork-on-clipboard(.webp, -800) | Pexels photo 7731328 | Insurance claim help (adjuster meeting) |
| img/p/*.webp (230 files) | Pexels; IDs in each file name and in `src/photos.json` | One photo per state/city page, never reused; 104 held for future city pages |

Pexels license: free to use, no attribution required. Credits are not shown on the site.
