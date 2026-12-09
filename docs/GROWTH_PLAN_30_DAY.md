# LX Obsidian Labs — 30-Day Growth Execution Plan

**Owner:** LX Obsidian Labs  
**Website:** https://www.lxobsidianportal.co.za  
**Repository:** lx-obsidian-labs/lx-obsidian-portal  
**Status:** Baseline and execution plan  
**Planning date:** 2026-12-09

## Strategic objective

Build a coordinated growth system that increases qualified business enquiries, strengthens brand authority, improves adoption of LX-owned products, and establishes LX Obsidian Labs as a credible South African AI and software engineering studio.

This plan distinguishes verified implementation from targets and assumptions. Do not publish unverified customer counts, project outcomes, uptime, satisfaction scores, certifications, partnerships, or performance claims.

## Operating principles

1. Preserve existing public URLs, working functionality, canonical host conventions, and Cloudflare deployment architecture.
2. Keep provider credentials and privileged secrets server-side in Cloudflare secrets; never put them in browser code or public repositories.
3. Treat every product capability, price, version, client reference, testimonial, and metric as a claim requiring evidence and an owner.
4. Measure lead quality and completed outcomes, not just page views or social impressions.
5. Keep the business-services journey clear while retaining separate pathways for learners and product users.
6. Use additive, reversible changes; test generated output as well as source files.

## Current baseline — observed 2026-12-09

- The live homepage presents business engineering services, product links, Obsidian Learn, student resources, a newsletter, and contact routes.
- Public services include software engineering, AI and workflow automation, and platforms/integrations.
- Public pricing examples include websites, mobile apps, AI automation, business systems, social media management, and website care. All prices and package inclusions must be reconciled against the current approved price list before promotion.
- The site has portfolio, case-study, downloads, insights, contact, FAQ, integrations, and product destinations.
- The repository uses a custom Node.js build, static HTML/CSS/JavaScript, Cloudflare Pages Functions, and Cloudflare D1.
- Repository documentation explicitly says production lead delivery, current deployment health, security testing, and performance results have not yet been independently confirmed.
- Repository's last visible commit in the connected GitHub view was 2026-11-30. Confirm current CI and deployment state before claiming the production release is verified.

## Workstream 1 — Revenue and conversion

### First 7 days
- Reconcile all public prices, package boundaries, hosting limitations, domain fees, taxes, support terms, and delivery assumptions.
- Test every quote/contact/WhatsApp path on mobile and desktop.
- Run controlled lead submissions and verify D1 persistence, reference generation, notification delivery, and failure handling. Use synthetic test data only.
- Define lead stages: New → Qualified → Discovery booked → Proposal sent → Won/Lost.
- Add a response owner and service-level target for each enquiry channel.
- Ensure every service page has one primary call to action and a clear next step.

### Days 8–30
- Publish a concise service landing page for each priority offer: business websites, custom software, AI automation, and business process systems.
- Create a quote intake that captures business problem, intended outcome, budget range, timeframe, users, and existing systems without making the form burdensome.
- Create a downloadable company capabilities profile and a project discovery workbook.
- Review enquiry quality weekly and revise offer messaging based on actual objections.

**Measures:** qualified enquiries, response time, discovery calls booked, proposals sent, proposal-to-win rate, and revenue attributed to the website.

## Workstream 2 — Brand authority and trust

- Standardize the brand name as **LX Obsidian Labs** across title tags, metadata, structured data, social profiles, documents, and product footers.
- Use the positioning: **South African AI and software engineering studio**. Support it with concrete evidence rather than broad superlatives.
- Reconcile founder/company history and location statements across the site.
- Replace unsupported numerical claims with verifiable evidence or remove them.
- Obtain explicit permission before publishing client names, logos, testimonials, or project screenshots.
- Publish 3 evidence-led case studies using a consistent format: problem, constraints, scope, architecture, delivery, screenshots, measured outcome, limitations, and current status.
- Create a single approved brand and claims register.

**Measures:** branded search impressions/clicks, referral domains, qualified partner enquiries, case-study engagement, and verified reviews/testimonials.

## Workstream 3 — Product adoption

Create a clear product directory with separate product pages. Each page must show:
- What the product does and who it is for.
- Current release/status and supported platforms.
- Verified screenshots or a short demonstration.
- Installation or access instructions.
- Privacy and data-handling summary.
- Known limitations and support route.
- A clear call to action: try, download, request access, or contact.

Initial product priorities:
1. Vista Watch — confirm current official name, release version, device compatibility, download integrity, and product support details before promoting.
2. Synapse AI — distinguish stable functionality from experimental or test-build functionality.
3. LX PDF Studio — explain on-device processing and supported operations accurately.
4. LX Pocket Business — clearly label beta/testing status and supported features.

Do not advertise planned features as released capabilities. Track product-page visits, outbound download/access clicks, successful onboarding where measurable, repeat use where privacy-compliant, and support issues.

## Workstream 4 — AI engineering differentiation

- Publish a dedicated AI and automation landing page aimed at South African SMEs and mid-market organisations.
- Lead with business use cases: document processing, enquiry triage, internal knowledge search, reporting assistance, and workflow automation.
- Explain integration options, human approval points, data boundaries, cost controls, and failure handling.
- Publish one technical article and one practical demonstration per week.
- Build a reusable AI pilot offer with a defined scope, acceptance criteria, data handling, and handover.
- Keep model-provider credentials in server-side Cloudflare secrets and use quotas, timeouts, allowlists, and monitoring.

**Measures:** AI landing-page enquiries, discovery calls, pilot proposals, pilot acceptance, and successful handovers.

## Workstream 5 — Search visibility and content

### Technical checks
- Verify canonical URLs and redirect behaviour for www/non-www and trailing slash variants.
- Validate sitemap.xml and robots.txt against live routes.
- Check indexability, page titles, meta descriptions, Open Graph images, structured data, and internal links.
- Run mobile usability, keyboard accessibility, and performance checks on priority pages.
- Confirm Search Console ownership, sitemap processing, and indexing status.

### Editorial cadence
- One useful South African business technology guide each week.
- One technical engineering article each week.
- One product demonstration/update each week.
- Repurpose each article into two LinkedIn posts and two short-form videos.
- Build topic clusters around website development costs in South Africa, business automation, custom software planning, AI workflow use cases, and education technology.

**Measures:** Search Console impressions, clicks, CTR, average position by query/page, indexed priority URLs, organic enquiries, and referring domains. Record a dated baseline before setting numerical growth targets.

## First 48-hour action list

1. Export and record current Search Console and analytics baselines.
2. Verify current production deployment, CI, and Cloudflare configuration.
3. Run controlled contact-form tests and confirm lead persistence/notification.
4. Reconcile all public prices and product versions.
5. Select the first three case studies that have sufficient evidence and publication permission.
6. Fix only confirmed high-impact inconsistencies; preserve URLs and regression-test every change.

## Weekly review

Every Friday, record:
- Website sessions and source/medium.
- Search Console impressions, clicks, CTR, and priority queries.
- Enquiries by channel and service.
- Qualified leads, discovery calls, proposals, wins, and revenue.
- Product-page visits and download/access actions.
- Published content and distribution results.
- Production incidents, broken links, form failures, and unresolved security findings.
- Next week's three highest-impact actions.

## Release gates

No production release until:
- Build and automated tests pass.
- Generated routes, navigation, sitemap, and redirects are verified.
- Contact and conversion journeys pass controlled end-to-end checks.
- Mobile and keyboard checks pass on priority routes.
- No secrets or customer data are included in the build.
- Rollback target and deployment owner are recorded.

**Important:** This is an execution plan, not evidence that the listed checks or outcomes have already been completed.
