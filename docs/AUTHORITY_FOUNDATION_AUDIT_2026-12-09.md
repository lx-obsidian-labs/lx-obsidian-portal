# LX Obsidian Labs — Authority Foundation Audit

**Audit date:** 2026-12-09  
**Scope:** Public homepage, selected product/service pages, sitemap/robots/redirects, repository architecture and CI configuration.  
**Branch:** `chore/authority-foundation-dec-2026`  
**Status:** Evidence-based desk audit; not a production penetration test or analytics export.

## Executive summary

The live site already has substantial breadth: business services, product pages, a portfolio/case-study area, insights, contact routes, downloads and Obsidian Learn. The next authority gain is not another large navigation expansion. It is consistency, proof, and a clearer separation between the corporate engineering proposition and the product/learning ecosystem.

**Recommended positioning:** South African AI and software engineering studio building practical software, intelligent automation and digital platforms.

## What is already present

- Homepage positions LX as a South African software engineering and digital services provider.
- Homepage exposes services, pricing examples, product links, portfolio, case studies, learning resources, newsletter and contact routes.
- Main HTML uses canonical URLs, Open Graph/Twitter metadata, Organization/WebSite structured data and a sitemap reference.
- `robots.txt` allows crawling and references the XML sitemap.
- Apex-to-www redirect is implemented in Cloudflare Pages middleware.
- Repository documents a static HTML/CSS/JS site, custom Node.js build, Cloudflare Pages Functions and D1.
- CI workflow runs documentation checks, API tests and build/output verification on pull requests and master pushes.
- Existing release verification checks required output assets, route artifacts and JavaScript syntax.

## Priority findings

### P0 — Claims and product accuracy

1. Homepage and About copy describe the company's origin/history. Confirm the exact legal/operating entity and founder-history wording before repeating it in press, structured data or partner materials.
2. Public price points and package inclusions need reconciliation against the current approved price list, including hosting limits, domain fees, taxes, support and delivery assumptions.
3. Vista landing page metadata references version 1.0.12, while the repository root contains older VistaCinema-named APK artifacts. Confirm the current signed release, download target, checksum, Android/TV compatibility and legacy download handling before promoting or deleting binaries.
4. Product pages should distinguish production, beta, experimental and planned capabilities. In particular, confirm current Synapse, PDF Studio and Pocket Business capabilities against their shipped builds.
5. Remove or substantiate every numerical claim, testimonial, customer logo, client outcome, certification and performance statement. Do not infer proof from internal project work.

### P1 — Authority and information architecture

1. The homepage serves business buyers, product users and learners. Keep all three pathways, but give business engineering a visibly dominant primary path and place product/learning journeys in clearly labelled secondary paths.
2. Existing case-study and portfolio destinations should be upgraded with evidence: problem, constraints, scope, architecture, implementation, screenshots, outcome, limitations and current status.
3. The insights section needs a consistent editorial taxonomy: AI & Automation, Software Engineering, Cloud & Security, Product Engineering, and South African Business Technology.
4. Add a transparent engineering standards page covering security, privacy, accessibility, testing, deployment and support only to the extent those practices are actually implemented.
5. Use one consistent company descriptor and brand name across titles, metadata, JSON-LD, footers, downloadable profiles and social profiles.

### P1 — Technical SEO and release hygiene

1. Sitemap entries show mixed last-modified dates, with several priority routes last marked October/November 2026. Reconcile dates against real content changes; never refresh dates just to appear current.
2. Validate every sitemap URL against the actual live route, canonical, response status and indexability. This desk audit did not perform a complete URL-by-URL crawl.
3. Confirm www/non-www and trailing-slash canonical behaviour with live HTTP response checks. Source code indicates apex-to-www handling; a full redirect matrix still needs runtime verification.
4. Check JSON-LD consistency across pages and validate that product offers, software application details and organization claims match live reality.
5. Run mobile, keyboard, screen-reader, Core Web Vitals and cross-browser checks against production. No lab or field performance scores are asserted in this audit.
6. Confirm the current GitHub Actions run and Cloudflare Pages deployment state. The workflow definition is present, but this audit did not establish a current successful run or production deployment.
7. Verify contact form delivery end-to-end with synthetic submissions and confirm D1 persistence, notification delivery, failure handling and deletion of test data. Repository tests are not proof of production delivery.

### P2 — Distribution and external recognition

1. Prepare a company capability profile and founder/company boilerplate using approved claims only.
2. Publish original technical work with diagrams, code excerpts and reproducible examples where appropriate.
3. Build relationships with relevant South African technology communities, universities, training providers, industry publications and business networks.
4. Seek editorial references and partnerships based on genuine contributions; do not buy links, fabricate reviews or use mass outreach.
5. Repurpose each substantial article into LinkedIn posts, short demonstrations and product updates.

## Current public message review

The homepage headline currently focuses on website development, apps and AI for South African businesses. This is commercially clear and should not be discarded. A more distinctive supporting line can establish the broader engineering identity:

**LX Obsidian Labs is a South African AI and software engineering studio building practical software, intelligent automation and digital platforms.**

Keep service pricing as a transparent commercial feature, subject to price-list verification.

## Repository-level observations

- Build scripts: custom Node.js build, verification and test scripts.
- Runtime/deployment: Cloudflare Pages, Pages Functions and D1 are documented.
- CI: Node.js 22; `npm ci`, `npm run check:docs`, `npm test`, and `npm run build`.
- Release guard: `scripts/verify.js` checks generated output, required assets, route artifacts and JavaScript syntax.
- Safety: preserve existing routes and redirects; do not expose provider keys in client bundles or repository files.
- This audit did not install dependencies, execute the build, run browser automation, inspect Cloudflare secrets, or submit production forms.

## Immediate next actions

1. Approve a single brand descriptor and founder/company history statement.
2. Approve the current service price list and product release matrix.
3. Verify current Vista Watch release and remove/redirect stale public download artifacts only after confirming consumers and compatibility.
4. Choose three case studies with evidence and permission to publish.
5. Export a dated Search Console and analytics baseline.
6. Run CI and a production smoke-test matrix.
7. Publish the first evidence-led technical article only after technical review.

## Acceptance criteria for closing this audit

- [ ] Company facts and claims approved by owner.
- [ ] Service prices and package terms reconciled.
- [ ] Product status/version/download matrix verified.
- [ ] Three case studies approved for publication.
- [ ] Sitemap and canonical/redirect matrix validated.
- [ ] Current CI run passes.
- [ ] Production forms verified with synthetic data.
- [ ] Mobile/accessibility/performance evidence recorded.
- [ ] Search Console and analytics baseline exported.
- [ ] Content distribution owners and cadence assigned.

**Important:** Findings above distinguish source-level observations from checks that still require production access or owner approval. No production website files were changed during this audit.


## Confirmed cross-page inconsistencies found in the live crawl

These are concrete editorial defects, not assumptions:

1. The homepage and Vista footer state the studio was founded in Eswatini in 2016, while the About page says it was founded in South Africa in 2016. The About page also describes the current product as “Vista Cinema”, while the product has been rebranded to Vista Watch. Obtain owner approval for one historically accurate company-origin statement and one current product name, then update every page and structured-data reference consistently.
2. The Vista product page currently labels the product “Meet Vista” and says “Formerly Vista Watch”, even though the current public brand is Vista Watch. The page's own body later says Vista Watch is the new name. Align the hero, page title, metadata, footer and downloads terminology.
3. The sitemap has many route last-modified dates between October and November 2026. Dates must reflect actual content modification; check that every listed URL resolves and has the intended canonical before changing the sitemap.
4. The repository root contains historical VistaCinema APK filenames while the live page advertises Vista Watch 1.0.12. The live release archive has older release links; verify every download target and checksum before removing or renaming any artifact.
5. The About page lists client/organization names and logos and explicitly says logos are not endorsements. Confirm written publication permission and the exact nature of each engagement before using these as client testimonials or implying endorsement.
6. The homepage and About page use different founder/company history narratives. The claims register must be approved before publishing press kits, proposals or founder bios.

## Production checks still outstanding

The live crawl and source inspection do not establish successful form submission, D1 persistence, email notification, full sitemap response coverage, Search Console indexing, analytics conversion tracking, Core Web Vitals, keyboard/screen-reader usability, Cloudflare secret configuration or physical Android/TV compatibility. These require controlled runtime tests and the corresponding account/device access.


## Owner-confirmed corrections and implementation update — 2026-12-09

The owner confirmed that LX Obsidian Labs began in Eswatini in 2016, that Vista Watch is the official product name, and that the published service pricing is current.

The authority branch now updates the company-origin wording and current product naming across the homepage, About page, Vista page, marketplace, portfolio, service and editorial pages, navigation/footer components, company directory, legal pages and AI-readable site information. The existing public service prices were intentionally left unchanged. The Vista page no longer describes the product as a former name; the current product identity is presented directly.

Remaining verification: run the repository CI/build and inspect its generated output for any retired-name leakage; confirm the preview deployment; validate all current download links and checksums before touching APK artifacts. Legacy technical migration scripts and historical release records may still contain the old name where needed to describe past artifacts or test the migration, but should not surface in current marketing copy.
