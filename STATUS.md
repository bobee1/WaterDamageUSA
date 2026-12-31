# DryRestorians — Build Status

Nationwide water damage restoration site. Brand **DryRestorians**, domain **dryrestorians.us** (live since 2026-12-11). Earlier names: DryBeacon, DryFlare.
Plan: "Nationwide Water Damage Local Services Site — Build Plan" (Claude doc). Rules: "Local Service Site SEO Criteria & AI Prompt" and "Blog Post Criteria & SEO Writing Prompt".

Last updated: 2026-12-31

## Previous
- Build 5 — Guides hub, 10 guides (1,230–1,642 words, FK 5.0–7.2), 55-term glossary with auto-links, branded featured images, helpful guides on service pages.
- Build 4 — Locations hub + 51 state pages (Census ACS + FEMA data, insurance and licensing notes, 71–79% unique); service-page local notes and near-you links.
- Build 1 — Foundation, trust and legal pages: generator (`build.py`), design system, header/footer, mobile call bar, breadcrumbs, base JSON-LD; About, Contact (form → Pages Function → Resend), Privacy, Terms, Disclaimer, Editorial Policy, Accessibility, 404; robots, sitemap, `_headers`, `_redirects`, manifest, icons; 4 Pexels WebP photos; audit 0 issues.
- Build 1b — Logo set and design system (Design System artifact "DryFlare"); contrast fixes.
- Build 1c — Palette B "Graphite + Signal Orange" (brand-dark #1d2329, beacon orange #ff7a1a, accent text #c2410c) to set DryFlare apart from the owner's city sites.
- Build 2 — Semrush keyword research (`research/`) and site plan doc "DryFlare Site Plan — Build 2 Keyword Research"; approved by owner on 2026-11-19.
- Build 3 — Home page, services hub and 10 service pages (1,040–1,343 words each); FAQ, Service and business schema; audit 0 issues; reading grade 5.7–8.2; responsive clean. Guide cards and glossary links wait for Build 5.
- Plan approved: one national brand, state → metro → city structure, all 50 states + DC, one toll-free number, Cloudflare free plan.
- Owner decisions: brand DryFlare; own-business call routing; 24/7; 10+ years in business; legal owner Anjam Javed; toll-free 1-800-555-0199; email added after the domain is bought.

## Update 2026-12-23 — Semrush Site Audit (MCP) and fixes
- Semrush project "DryRestorians" (ID 32476991) set up through the MCP connector (SewerRoster project deleted at the owner's request to free a slot). Site Audit: mobile crawler, 500-page limit, manual schedule.
- First crawl (Dec 23): 247 pages, Site Health 95%, AI Search Health 89%. 217 errors, 501 warnings, 236 notices. 0 blocked pages; crawl depth 0–2.
- Error — 217 invalid structured data items: the LocalBusiness (HomeAndConstructionBusiness) node had no `address`, which that type requires. The business has no storefront, so the node was removed rather than given an address. Its phone (contactPoint, 24/7), description and offer catalog now sit on the Organization node; Service `provider` points to the Organization.
- Warning — 486 unminified JS files (site.js and ga.js on every page). CSS was already minified. `build.py` now minifies `public/js/*.js` with esbuild (`npm i` once; `node_modules/` is ignored). JS is 34% smaller; menu and form tested in Chrome. Script URLs now carry a content hash (`/js/site.js?v=…`), so a changed file gets a new URL and no browser or crawler keeps the old copy.
- Warning — 15 broken external links (6 URLs), each replaced with a checked page: CDC floods toolkit → CDC "Reentering your flooded home" (sewage guide; also HVAC page, replacing CDC appliances PSA); AOL canal article → City of Cape Coral history (canal figure now "more than 400 miles", matching the source); Ann Arbor news article → City of Ann Arbor offset-mitigation PDF (1998/2000 backups, FDD program 2001–2012); TDI home page (500 to crawlers) → TDI homeowners complaint page; TDLR mold page → TDLR mold FAQ.
- Notice — llms.txt missing: build now writes `/llms.txt` (services, guides, key pages) from live page data.
- Notice — 234 external links returned 403: FEMA and state agency sites block crawler bots; the pages load for visitors. No change.
- Notice — www.dryrestorians.us has no HSTS: the www → apex redirect runs in Cloudflare before Pages headers. Owner: Cloudflare → SSL/TLS → Edge Certificates → enable HSTS (include subdomains).
- Checks: audit 0 issues, site audit clean, readability pass.
- Final crawl (after versioned JS URLs): **Site Health 100%, AI Search Health 100%, 0 errors, 0 warnings, 0 broken pages.** Left: 2 notices — 239 external 403s (FEMA and state sites block bots) and HSTS on www (owner, Cloudflare).
- Second crawl: Site Health 95% → 98%, AI Search Health 89% → 100%, errors 217 → 0, broken pages 1 → 0. Still listed: unminified JS (Semrush reused its first check of the same JS URLs, now fixed with versioned URLs); 10 broken links, all to the TDI complaint page, which returns 500 only to crawlers (loads for visitors, like TDI's home page); 235 external 403s; HSTS on www.

## Update 2026-12-14 — Search engines and analytics
- Owner: Google Search Console verified, sitemap submitted, 243 pages discovered; site added to Bing Webmaster Tools.
- GA4 measurement ID G-Y1KJ1JGXR1 (in `src/site.json` as `ga4_id`) on every page through `/js/ga.js`. It runs only on dryrestorians.us (not pages.dev or local tests) and loads Google's script after the page finishes loading. Lead events: `click_to_call` (any tel: link) and `generate_lead` (contact form sent, from site.js).
- CSP allows www.googletagmanager.com, *.google-analytics.com, *.analytics.google.com. Privacy policy now discloses Google Analytics cookies, data collected and the opt-out (effective December 14, 2026).

## Current — Build 8 Part 2: 5 pages, one at a time (done)
- Owner: Part 2 built one page at a time. Semrush not used (owner rule, Dec 25); keyword data comes from the validated page plan, competitor depth and terms from reading the top-ranking pages.
- **Page 1 — /services/contents-restoration/** (plan #265, primary keyword "contents restoration", 590/mo, KD 14%). 1,825 words body + FAQ vs SERVPRO's pack-out page ~850 (ServiceMaster ~350); 16/16 related terms (pack-out, inventory, salvageable, climate-controlled storage, furniture, textiles, electronics, documents, photos, freeze-drying, deodorizing, pack-back, adjuster, personal property coverage, replacement cost). Item-by-item table, pack-out vs clean-in-place table, 6-step pack-out process, first steps, claims checklist, business section, local note, 7 FAQs, Service + FAQPage schema.
- Sources (each checked): County of San Mateo DEM (pack-out procedures), FEMA family treasures fact sheet, EPA mold guide Table 1, EPA flooded home, NAIC homeowners claim guide; linked in the text where used.
- Photos: Pexels 7203848 (hero, wrapping dishes) and 7203964 (labeling boxes), WebP 1400 + 800; look-alike check clean (closest distance 16).
- Linking: added to services.json (footer, sidebar, hub grid, schema catalog) and the services hub table; in-text links from flood, extraction, commercial, burst pipe and basement pages and the homeowners and renters insurance guides.
- Checks: audit 0 issues (245 pages), readability FK 7.3, uniqueness pass, Lighthouse 100/100/100/100 mobile and desktop (LCP 1.0 s mobile), no overflow at 360/768/1024/1440.
- **Page 2 — /services/water-damage-odor-removal/** (plan #276, primary keyword "water damage smell", 50/mo, KD 2%). Hub for the odor cluster: sub-pages own "musty smell in house", "wet carpet smell", "sewage smell in house", "odor removal service" (Build 9) and the ozone / hydroxyl / thermal fogging guides, so methods stay summary-level here. 1,984 words body + FAQ vs Steamatic's exact-match page ~800 (Rytech ~380); 21/21 terms. Smell → cause → action table, gas-leak safety section, why smells linger (mVOCs), where odors hide, first steps, 7-step process, ozone caution, DIY vs pro table, timing, insurance, local note, 7 FAQs.
- Sources (each checked): EPA "What does mold smell like?", EPA ozone generators, OSHA hydrogen sulfide, PHMSA gas emergencies, EPA mold guide Table 1.
- Photos: Pexels 4114712 (hero, 4:3 crop) and 12081797 (blistered paint), WebP 1400 + 800; look-alike check clean (closest 18).
- Linking: services.json and hub table (new row; the mold row stays for visible mold); in-text links from basement, sewage, emergency, mitigation, contents, HVAC pages and the mold and dehumidifier guides. No city/state problem rows mention odors.
- Checks: audit 0 issues (246 pages), FK 5.6, uniqueness pass, Lighthouse 100 x4 mobile and desktop, no overflow at 4 widths.
- **Page 3 — /services/fire-sprinkler-water-damage/** (plan #299, primary keyword "fire sprinkler water damage", 50/mo, KD 4%). Hub for the sprinkler cluster: sub-pages own "fire sprinkler leaking" (Build 11), "frozen fire sprinkler pipes", "fire and water damage restoration" (Build 9), "water damage after fire" and "how to shut off fire sprinkler system", so those stay brief. 1,970 words body + FAQ vs SERVPRO's sprinkler page ~1,200 (ServiceMaster by Zaba ~700); 21/21 terms. First steps, how heads open, system types table (wet, dry, pre-action, deluge), accidental-discharge causes, why sprinkler water is dirty (Category 2), 8-step cleanup, homes/condos/commercial, insurance checklist, prevention, local note, 7 FAQs.
- Sources (each checked): Frederick County MD Fire & Rescue (10–26 gpm, single head, hoses 10x), Kansas State Fire Marshal, University of Michigan EHS (fire protection water = Category 2), Adjusters International (commercial coverage, protective safeguards), EPA Table 1.
- Photos: Pexels 12045663 (hero, sprinkler riser and control valve, 4:3 crop) and 41519141 (sprinkler alarm bell); look-alike check clean (closest 18).
- Linking: services.json and hub table; links from the emergency and commercial pages, a new cause row in the ceiling table and a new row in the condo insurance table.
- Audit change: home page sanity band 1,200–1,800 → 1,200–2,600 words. The home grid lists every service card (19 now), so it grows with the catalog; per-page targets (#98) still apply.
- Checks: audit 0 issues (247 pages), FK 7.1, uniqueness pass, Lighthouse 100 x4 mobile and desktop, no overflow at 4 widths (also on the ceiling, condo and services hub pages that changed).
- **Page 4 — /services/condo-apartment-mobile-home-water-damage/** (plan #315, primary keyword "water damage in condos, apartments and mobile homes"; the home page keeps "water damage restoration"). Hub for property types: sub-pages own "condo water damage", "apartment water damage" (Build 10), "mobile home water damage" (Build 11), mobile home subfloor and belly wrap, "historic home restoration" and the rental/landlord guides; RVs and boats are out of scope (mentioned only). 2,375 words body + FAQ vs the deepest competitor, mobilehomeliving.org's mobile home guide (~2,300; PuroClean Howell condo hub ~1,500, BELFOR multifamily ~350); 23/23 terms. Property-type table; condos (between-floor cavities, unit-above steps, master policy types table, assessments), co-ops; apartments and rentals (tenant and owner checklists); mobile and manufactured homes (belly wrap, ducts, 6-step drying, flood repairs, prevention); townhouses; high-rises; older and historic homes; vacant and seasonal homes; multi-party coordination; local note; 7 FAQs.
- Sources (each checked): Washington State Insurance Commissioner (condo master vs HO-6, policy types, deductibles, loss assessment), Minnesota DLI (manufactured home flood repairs), AccuServe (drying mobile homes), State Historical Society of North Dakota (flood-damaged older buildings).
- Photos: Pexels 5403840 (hero, condo/apartment building) and 29239244 (mobile home with skirting); look-alike check clean (closest 18).
- Linking: services.json and hub table; in-text links from burst pipe, ceiling, commercial and leak detection pages and the condo and renters insurance guides. 49 city/state problem rows repointed where the property type is the problem (unit-to-unit and condo leaks, leaks under mobile homes, rentals, historic drying, seasonal condos); rows about AC overflows, frozen pipes, storms, mold and basements keep their specific service link.
- Checks: audit 0 issues (248 pages), FK 7.7, uniqueness pass, Lighthouse 100 x4 mobile and desktop, no overflow at 4 widths (new page, hub, home, sample city/state pages).
- **Page 5 — /services/water-damage-insurance-claims/** (plan #328, primary keyword "water damage insurance claim", 720/mo, KD 53%). Owns the claim process; the homeowners/renters/condo guides keep "does … cover water damage" and now hand off here; sibling guides (water damage claim, direct billing, adjuster meeting, denied claims, public adjuster, flood and backup coverage) stay summary-level. 2,135 words body + FAQ vs insurance.com ~2,000 (SERVPRO claim tips ~1,600, Policygenius ~1,100); 24/24 terms. Coverage table, 9-step filing, what we document (incl. Xactimate), claim file checklist, adjuster meeting, payments table (deductible, ACV, RCV, recoverable depreciation, ALE, sublimits), delay/denial reasons, dispute steps (appraisal, public adjuster, state department), flood claims (proof of loss 60 days), should-you-file, direct billing, local note (hurricane deductibles), 7 FAQs; states it isn't legal advice.
- Sources (each checked): Insurance Information Institute (homeowner claim duties), Washington State Insurance Commissioner (sudden vs gradual, mold limits), Maine Bureau of Insurance (temporary repairs, ACV first, mortgage on check), NAIC (filing checklist), FEMA (flood claim steps).
- Photos: Pexels 7735634 (hero, home insurance policy form, 4:3 crop) and 7731328 (reviewing paperwork); look-alike check clean (closest 20).
- Linking: services.json and hub table; contextual links from the insurance sections of 12 service pages (appliance, burst pipe, emergency, HVAC, repair, extraction, leak detection, mitigation, mold, sewage, storm, commercial) and the homeowners, renters and condo insurance guides. No city/state problem rows are about claims.
- Checks: audit 0 issues (249 pages), FK 7.2, uniqueness pass, Lighthouse 100 x4 mobile and desktop; full-site overflow check, all 248 sitemap pages at 360 and 1440: none.
- **Part 2 complete:** contents restoration, water damage odor removal, fire sprinkler water damage, condos/apartments/mobile homes hub, insurance claim help. Build 8 has 17 pages left.
- Next: Build 8 Part 3 (5 pages, one at a time, by demand): water damage prevention hub (#340), AC leaking water (#222, 3,600/mo), mold in air ducts (#242, 2,900), furnace leaking water (#230, 1,600), boiler leaking water (#249, 720). Then Part 4 (mini-split, air handler, radiator, heat pump, water in ductwork), Part 5 (baseboard heater, AC leak through ceiling, flooded furnace, flooded ductwork, radiant floor leak) and Part 6 (flooded AC unit, flooded heat pump).

## Previous — Build 8 Part 1: 5 service pages (done)
- Owner: Build 8 split into batches of 5. Live: /services/emergency-water-damage/ (emergency water damage services, 880/mo), /services/water-leak-detection/ (water leak detection, 14,800), /services/appliance-leak-water-damage/ (appliance leak water damage cleanup), /services/basement-flooding/ (flooded basement 14,800 / basement flooding 12,100), /services/hvac-water-damage/ (HVAC / AC drain line leak water damage, 320).
- Depth vs top-ranking competitors (body + FAQ): emergency 2,080 vs Paul Davis ~1,500; leak detection ~2,360 vs PuroClean ~2,300; appliance 1,681 vs ServiceMaster ~950; basement 1,772 vs SERVPRO ~300; HVAC ~1,470 vs Restoration 1 ~650. Hubs stay summary-level where future sub-service pages will own a term (e.g. slab leak detection, AC leaking water).
- Each page: quick answer, decision tables, step lists, process, prevention, insurance and local notes, 7 FAQs, Service + FAQPage schema, 3–4 checked sources (EPA, CDC, FEMA, DOE, Triple-I), related services, guides and state links. Reading grade 6.0–6.9.
- Photos: 7 new Pexels photos (WebP 1400 + 800); 3 first picks were already on city pages under other names, so the look-alike check caught them and they were swapped.
- Linking: new services added to services.json (footer, sidebar, hub grid, schema catalog) and the services hub table; in-text links from 10 service pages and 9 guides; 189 city/state problem rows repointed to the matching new page.
- Length rule (owner, register #98): word count is set per page from its related terms and the top competitors' word counts. Each page's `seo` front-matter block holds the primary keyword, competitor URL and word count, and related terms; the audit checks body + FAQ ≥ competitor and every term present.
- Checks: audit 0 issues (244 pages); site audit clean; readability pass; uniqueness pass; Lighthouse 99–100 mobile and 100 desktop on all 5; no overflow at 4 widths on 243 pages.
- Semrush API account is disabled (owner to contact Semrush); competitor depth was checked with web search.
- Next: Build 8 Part 2 (next 5: contents restoration & pack-out, odor removal, fire sprinkler water damage, special property types hub, insurance & claims).

## Previous — Pre-Build 8 review (done)
- Keyword targeting: all 239 pages checked against the Semrush data. City pages target "water damage restoration {city}", state pages "water damage restoration in {state}", services and guides their validated terms. Fixed 6 titles/H1s that claimed terms the page plan gives to future pages: mold remediation H1 (dropped "mold removal"), flood ("flood cleanup"), sewage ("sewage backup"), water mitigation ("structural drying"), ceiling repair title ("stains"), frozen pipes guide title ("thaw"). Page plan #127 "water damaged ceiling repair" has the same Semrush term as the existing ceiling page, so it is now covered there (264 new pages planned, not 265).
- Readability: the longer brand name pushed 13 state/city pages just over grade 9 (9.0–9.2). Fixed by cutting repeated brand mentions in templates ("Call us…", "Our crews cover…") and simplifying 3 sentences; all pages ≤ 9 again.
- Caching: images re-made for the rename (default social image, app icons, 15 guide images) kept their file names under a 1-year immutable cache, so their URLs now carry `?v=2`. Audit ignores the version tag when checking files.
- Live checks on dryrestorians.us: all 238 sitemap URLs return 200; `/services` and `/index.html` redirect; 404 returns 404; HTTPS, HSTS, CSP and cache headers present; dryrestorians.pages.dev sends noindex with canonical to dryrestorians.us.
- Speed and devices: Lighthouse mobile 99–100 and desktop 100 in all four categories on home, service, guide, state and city pages (mobile LCP 1.1–1.8 s, CLS 0); no horizontal overflow on any page at 360/768/1024/1440; no JavaScript errors.
- www.dryrestorians.us now 301-redirects to dryrestorians.us with the path kept (owner added a Cloudflare redirect rule; verified 2026-12-11).

## Previous — Rename to DryRestorians and go live (done)
- Live at **https://dryrestorians.us** (owner connected the domain to the Cloudflare Pages project). Brand is now **DryRestorians** (was DryFlare).
- Changed everywhere: page text, titles, meta descriptions, schema, canonical URLs, sitemap, robots.txt, logo and wordmark (Inter Display ExtraBold outlines, `scripts/make_logo.py`), favicon and app icons, default social image, all 15 guide images, manifest, lead email template. Brand files renamed `img/brand/dryrestorians-*.svg`.
- Search: every page except the 404 sends `index,follow`; robots.txt allows all and points to the dryrestorians.us sitemap. Only the `*.pages.dev` copy keeps `X-Robots-Tag: noindex`, so Google indexes one copy (dryrestorians.us), not two.
- The longer name pushed 7 titles/descriptions over limits; all shortened. Header logo widened to 240×40; fits at 360 px next to the Menu button.
- Checks: audit 0 issues (239 pages); uniqueness pass; no "DryFlare" left in the built site.
- On hold (owner): real phone number (placeholder 1-800-555-0199 stays for now), business email + Resend key.
- Research for the next phase: Semrush keyword tree (353 nodes) and Census list of 8,521 places with 5,000+ people.
- Coverage plan (register #89–91): every keyword-tree node gets its own page (~343 new); any search counts as demand, even a Semrush 0; near-duplicates are separated by content clusters, each page owning one distinct primary keyword. Scope (register #92): water damage only; HVAC only where water damage is involved (16 service pages + ~8 prevention guides; no HVAC repair pages).
- Page plan (register #93, `research/11-page-plan.csv`): 121 new service pages + 143 new guides = 264 new pages over Builds 8–18; 65 out-of-scope nodes get no page. Build 8 runs in batches of 5 (owner).

## Previous — Full-site audit and fixes (done)
- Scope: all 239 pages checked for SEO, topical authority, bugs, speed and responsiveness. New whole-site checker `scripts/siteaudit.py` (broken links/images, titles, descriptions, canonicals, H1s, heading order, duplicate IDs, JSON-LD, orphans, sitemap, redirects, page weight).
- Bug fixed — hidden photo repeats: 7 city pages used pictures that were pixel-for-pixel copies of photos on the home, about and service pages (older image set, different file names), and 2 state pages (NC, MD) used color and black-and-white copies of the same shot. All 9 swapped; the audit now compares image content (perceptual hash), not just file names.
- Accessibility fixed: footer call button had white text on orange (2.6:1 contrast); now dark text. Lighthouse mobile is 100/100/100/100 (performance, accessibility, best practices, SEO) on home, city and guide pages; LCP 1.1–1.7 s, CLS 0.
- Topical authority: all 201 city and state pages now link 2–3 guides matched to their own risks (before: none did). Guides now link to the right service pages (process, cost and insurance guides had none). Five new guides from the keyword research: how to prevent frozen pipes, what to do if your basement floods, mold after water damage, does condo insurance cover water damage, signs of water damage in walls (1,202–1,453 words, sources cited). Service pages and the sidebar point to them.
- Minor: Disclaimer title lengthened.
- Checked clean: no broken links or images, no duplicate titles or descriptions, canonicals correct, one H1 per page, valid JSON-LD, no orphans, sitemap complete (238 URLs), no overflow at 1440/1024/768/360 on any page, no JavaScript errors, mobile menu and form validation work.

## Previous — Build 7 Part 4: 25 city pages (done) — Build 7 complete
- Live: Chesapeake, Buffalo, Fort Wayne, Oklahoma City, Providence, Parker CO, Hartford, Aurora CO, Huntsville, Worcester, Stamford, St. Petersburg, Pensacola, Olympia, Little Rock, Kansas City KS, Jersey City, Fargo, El Paso, Chattanooga, Winston-Salem, Toledo, Stockton, Sioux Falls, Portland ME. ("Palm Beach" skipped as ambiguous, as in 7.1.)
- Local angles with checked events, for example: Fort Wayne's 1982 flood fight, Buffalo's December 2022 blizzard, Portland ME's record 14.57 ft tide (Jan 2024), Pensacola's April 2014 rain, Fargo's 2009 Red River crest, Stamford's hurricane barrier, Helene and Milton in St. Petersburg, the 1951 Kansas River flood in KCK, and Little Rock's 2023 tornado. El Paso's 2011 freeze wording was corrected after checking.
- Linking: Parker and Aurora → Denver, Stamford and Jersey City → New York, St. Petersburg → Tampa, Kansas City KS → Kansas City MO, Chesapeake → Virginia Beach. Every new page has 3+ in-text inbound links.
- Photos: 20 new Pexels photos (winter, ice dams, flood, rain); every page has its own photo; look-alike roofer shots and one foreign-looking aerial swapped after visual review.
- Checks: audit 0 issues (234 pages); FK ≤ 8.6; uniqueness ≥ 73.1% (avg 76.8%); 845–890 words; JSON-LD valid; no overflow at 4 widths; pages ≤ 38 KB.
- Build 7 totals: 100 new city pages (150 metro/city pages overall); 277 photos in the library, none repeated.

## Previous — Build 7 Part 3: 25 city pages (done)
- Live: Durham, Augusta, Rochester NY, Birmingham, Riverside, Spokane, Savannah, Rapid City, Lakewood CO, Bakersfield, Allentown, Harrisburg, Wilmington NC, Tallahassee, Syracuse, Santa Ana, Salem OR, Port St. Lucie, Overland Park, Oakland, Melbourne FL, Honolulu, Henderson NV, Flagstaff, Detroit. ("Mobile AL" skipped: its keyword mostly means mobile services.)
- Each page has its own local angle and checked events, for example: Helene in Augusta (2024), Village Creek buyouts in Birmingham, the 1972 Rapid City flood, Agnes and Lee in Harrisburg, Florence in Wilmington, the Museum Fire floods in Flagstaff (2021), Detroit's June 2021 basement floods, Oakland's sewer lateral rules and Honolulu condo leaks. A fact check fixed one claim: Debby's rain in Savannah (about 10 inches, not over a foot).
- Linking: Lakewood → Denver, Santa Ana → Los Angeles, Overland Park → Kansas City, Oakland → San Francisco, Henderson → Las Vegas. Honolulu gets links from the ceiling and burst pipe service pages; Tallahassee from Jacksonville.
- Photos: 12 new Pexels photos added; each page has its own photo. A review sheet caught look-alike shots (one roofing crew, one aerial tornado shoot), which were swapped.
- Checks: audit 0 issues (209 pages); FK ≤ 8.8; uniqueness ≥ 74.4% (avg 77.1%); 817–917 words; 3+ in-text inbound links each; JSON-LD valid; no overflow at 4 widths; pages ≤ 38 KB.

## Previous — Build 7 Part 2: 25 city pages (done)
- Live: Fresno, Naperville, Joliet, Daytona Beach, Clearwater, Louisville, Des Moines, Albuquerque, Boulder, Castle Rock, Cape Coral, Naples, Akron, Baton Rouge, New Orleans, Arlington TX, Boca Raton, Ann Arbor, Richmond, Missoula, Ogden, Madison, Lakeland, Springfield MO, Albany NY.
- Same build rules as Part 1: Census ACS housing table, checked ZIPs, hand-written local risks with verified events (Ian 2022 in Cape Coral, Naples and Daytona; Helene 2024 in Clearwater; Milton 2024 in Lakeland; the 2016 Baton Rouge flood; the 2013 Boulder flood), local problems table, tips, neighborhoods, insurance notes and a city-specific FAQ. Claims I couldn't confirm were cut or softened.
- Suburbs linked to their hubs: Naperville and Joliet → Chicago; Clearwater → Tampa; Boulder and Castle Rock → Denver; Cape Coral → Fort Myers; Arlington → Dallas; Ogden → Salt Lake City.
- Each page has its own photo. A review sheet caught near-duplicates from the same shoot (four pages showing the same flooded house, two the same creek), so those photos were swapped out.
- Checks: audit 0 issues (184 pages); FK ≤ 8.7; uniqueness ≥ 74.4% vs closest (avg 77.1%); 834–891 words; 3+ in-text inbound links each; no overflow at 1440/1024/768/360; pages ≤ 39 KB.

## Previous — No repeated photos (done)
- Every page now has its own photo. 126 state and city pages each have a different Pexels photo matched to their main risk (storm, flood, frozen pipes, mold, ceiling leaks, repairs), with alt text that describes what the photo actually shows.
- The home, about, contact, water extraction and flood pages no longer share photos.
- 230 photos in the library (`src/photos.json`); 104 are unused and held for Parts 2–4, so new city pages also get unique photos.
- The audit now fails the build if any photo appears on two pages.

## Previous — Build 7 Part 1: 25 city pages (done)
- Build 7 = 100 city pages in 4 parts of 25, ranked by search value. Part 1 (live): Frisco, Plano, Fort Collins, Tacoma, Bellevue, Everett, Mesa, Gilbert, Chandler, Scottsdale, Irvine, Anaheim, Long Beach, Sarasota, Miami, Wichita, Tulsa, Baltimore, Greensboro, Columbia SC, Grand Rapids, Knoxville, Lexington, Reno, Provo.
- Each page: Census ACS housing table, checked ZIP codes, a hand-written "why water damage here is different" built on that city's own risks and a verified local event, a local problems table, tips, neighborhoods, insurance notes and an FAQ specific to that city. Same-metro suburbs take different angles (e.g. Mesa mobile homes, Gilbert tile roofs, Chandler copper pinholes, Scottsdale empty seasonal homes).
- Linking: metro hubs now list their suburbs; nearby links run both ways; every new page has 3–6 in-text inbound links.
- Checks: audit 0 issues (159 pages); readability 6.2–8.4; uniqueness ≥ 75.2% vs closest page; valid schema; no overflow at 4 widths; pages ≤ 38 KB.

## Previous — Rename to DryFlare (done)
- DryBeacon was already in use by a nationwide water damage site (drybeacon.us), so the brand is now **DryFlare**, domain **dryflare.com** (unregistered as of 2026-11-19; buy it soon).
- Changed everywhere: page text, titles, schema, canonical URLs, logo and wordmark, favicon and app icons, social image, guide header images, manifest, lead email template.
- Kept: the drop-and-light icon, colors, layout and all URLs. The owner created a new Cloudflare Pages project `dryflare`; preview is now dryflare.pages.dev (noindexed).
- Checks: audit 0 issues; readability and uniqueness pass; no old-name text left in the built site.

## Previous — Layout fix (done)
- Content was indented past the header and capped at 820px, leaving an empty right band on desktop. Now: content lines up with the logo and hero on every page.
- Desktop (above 1024px): two columns, content plus a sticky 300px sidebar with a call card, the services list (current page marked), "More locations" on state/city pages, and popular guides.
- Tablet and phone: single full-width column; sidebar hidden (the footer and in-text links already cover it).
- Audit, readability and uniqueness checks now read only the content column, so the sidebar doesn't count toward word counts.
- Checked all 133 pages at 1440/1280/1024/768/360: no overflow, content edge aligned with the header on every page.

## Previous — Build 6: City scoring + first 50 metro pages (done)
- Semrush: 80 more city keywords scored (820 units; 39,180 left), merged with the Build 2 sample of 100 (`research/02-city-demand.csv`, `research/08-city-demand-batch2.csv`). Ranked by value score = searches × CPC (floor $20); suburbs held for Build 7 city pages.
- 50 metro pages at `/locations/<state>/<city>/` (Dallas, Austin, LA, Las Vegas, San Diego, Atlanta, Houston … Omaha, San Francisco), 800–1,050 words each.
- Each page: Census ACS housing table for the city (`research/09-metro-acs.json`), county and sample ZIP codes, hand-written "why water damage here is different" with verified local events and landmarks, local problems table linked to services, tips, neighborhoods and suburbs, insurance note linked to the state page, 4 FAQs, service cards, nearby metros.
- Schema: Service with areaServed City (sameAs Wikipedia, containedInPlace county), FAQPage, BreadcrumbList (Home › Locations › State › City).
- Links: state pages list their metro pages in text; Locations hub has a "Top metro areas" list; each metro links 3 nearby metros in text; every metro has 2+ in-text inbound links plus its state page.
- Checks: audit 0 issues (134 pages); readability ≤ 9; uniqueness 75–80% per metro page vs its closest (rule ≥ 60%); responsive clean on all 52 checked pages.

## Coming
| Build | Scope | Needs from owner |
| --- | --- | --- |
| Launch leftovers | Real toll-free number, email + Resend key, Search Console + GA4 | Number, email, Resend key, GSC/GA4 access |
| Build 8+ | Coverage plan: missing services, sub-services, city tiers, full ZIP/neighborhood coverage | Plan approval |

## Deployment
- Live domain: https://dryrestorians.us (since 2026-12-11).
- Host: Cloudflare Pages, project now served at dryrestorians.pages.dev (noindexed), Git-connected to `bobee1/WaterDamageUSA` (branch `main`). Live at https://dryflare.pages.dev/ (new project created 2026-11-19 after the rename; the old drybeacon project can be deleted); pushes to `main` redeploy automatically (confirmed).
- Settings: framework preset None, no build command, build output directory `public`, root directory blank. `functions/` is picked up automatically for the contact form.
- Live checks (2026-11-19): all 133 sitemap URLs return 200; 404 page returns 404 with noindex; security headers (CSP, HSTS, X-Frame-Options) present; images served as WebP with a 1-year cache; `/services` redirects to `/services/`; contact form endpoint answers (validation works; email sending waits for Resend keys).
- The `*.pages.dev` copy sends `X-Robots-Tag: noindex` (set in `_headers`) so only dryrestorians.us is indexed.

## Open items
- **Phone number:** 1-800-555-0199 is in the 555-01xx range reserved for fiction and cannot receive calls. Replace `phone_display` / `phone_e164` in `src/site.json` (owner will supply).
- **Email:** add to `src/site.json` once the owner sets up a dryrestorians.us mailbox.
- **HSTS on www:** enable HSTS in Cloudflare (SSL/TLS → Edge Certificates) so www.dryrestorians.us sends it too.
- **Resend env vars** for the contact form: `RESEND_API_KEY`, `LEAD_TO_EMAIL`, `LEAD_FROM_EMAIL`.

## How to build
```
npm i                     # once: installs esbuild for JS minifying
python3 build.py          # writes public/ (incl. llms.txt, minified JS)
python3 scripts/audit.py  # must print "PASS: 0 issues"
python3 scripts/readability.py   # reading grade <= 9, no repeated paragraphs
python3 scripts/uniqueness.py    # state pages >= 60% unique
python3 scripts/make_post_images.py  # after adding or retitling a guide
```
Cloudflare Pages: build output directory `public`, no build command needed (output is committed); `functions/` holds the form endpoint.
