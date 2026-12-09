# LX Technical Journal — First Three Editorial Assignments

**Editorial standard:** Original, technically accurate, authored or reviewed by an LX engineer, date-stamped, with source links for external facts. Demonstrations must use safe test data. Avoid generic AI-generated filler and unsupported superlatives.

## Article 1 — Building Secure AI Applications with Cloudflare Workers

**Audience:** South African developers, software teams and business technology decision-makers.  
**Search intent:** Learn how to integrate an AI provider without exposing privileged API credentials.

### Proposed outline
1. Why browser-side provider keys are unsafe.
2. Request flow: browser → Cloudflare Worker → model provider → validated response.
3. Store provider credentials as Worker secrets, not source code, build variables or APK assets.
4. Validate inputs, enforce size limits, allowlist model identifiers and set timeouts.
5. Add rate limits, abuse controls, quotas and cost monitoring.
6. Redact sensitive data from logs and define retention.
7. Handle provider errors, retries and graceful degradation.
8. Test the Worker with synthetic data and document deployment/rollback.
9. When this architecture is not enough: queues, durable workflows, identity and enterprise controls.

**Required original evidence:** architecture diagram, sanitized Worker example, request/response tests and a clear list of limitations.  
**CTA:** Discuss a scoped AI integration with LX Obsidian Labs.

## Article 2 — Planning a Custom Business Software Project in South Africa

**Audience:** SME owners, operations managers and non-technical founders.  
**Search intent:** Understand scope, budget drivers and delivery risks before requesting a software quote.

### Proposed outline
1. Start with the business process, not a technology stack.
2. Map users, roles, current workflow and pain points.
3. Define measurable acceptance criteria.
4. Identify integrations, data migration and ownership.
5. Budget drivers: scope, integrations, security, support and hosting.
6. Decide what belongs in an MVP and what can wait.
7. Data protection, access control, backups and continuity.
8. Test with real workflows before launch.
9. Handover, documentation, support and change management.
10. A practical discovery brief checklist.

**Required original evidence:** anonymized workflow example, sample requirements table and an explicit explanation of what a quote includes/excludes.  
**CTA:** Request a project discovery conversation.

## Article 3 — Engineering an Android TV Experience: Focus, Navigation and Compatibility

**Audience:** Android developers and product teams building TV applications.  
**Search intent:** Understand the engineering differences between phone-first and television interfaces.

### Proposed outline
1. Why a touch-first layout fails on television.
2. D-pad focus order and visible focus states.
3. Scroll containers, nested focus and focus restoration.
4. Remote-control navigation and back behaviour.
5. Overscan, typography, viewing distance and safe areas.
6. Performance and memory constraints on low-powered devices.
7. Compatibility testing across emulators and physical devices.
8. Accessibility and predictable interaction.
9. Release validation and regression testing.

**Required original evidence:** screenshots or video from a tested build, device/OS test matrix, focus-navigation test cases and honest limitations.  
**CTA:** Explore LX product engineering and Android development.

## Publication checklist

- [ ] Engineer author/reviewer assigned.
- [ ] Technical claims verified against current implementation or authoritative documentation.
- [ ] Code samples tested and secrets removed.
- [ ] Screenshots/diagrams created by LX or licensed for use.
- [ ] Sources linked and publication date included.
- [ ] Title, description, canonical and social preview checked.
- [ ] Internal links to relevant service/product/case-study pages added.
- [ ] One LinkedIn summary and one short demonstration prepared.
- [ ] Corrections/contact route included.
