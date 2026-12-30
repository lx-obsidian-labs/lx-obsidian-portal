# LX Obsidian Portal

**Documentation:** [Documentation index](docs/DOCS_INDEX.md)

**Company website and product portfolio | LX Obsidian Labs**

This repository supports the web presence of LX Obsidian Labs and its software products. The studio began in Swaziland (now Eswatini) in 2016; founder Nathan Vilane relocated to South Africa in 2020.

**Website:** https://www.lxobsidianportal.co.za

**Development stage:** Active development / iterative release. Production status must be checked against the deployed site.  
**Latest inspected CI evidence (2026-12-17):** [Verify portal run #306](https://github.com/lx-obsidian-labs/lx-obsidian-portal/actions/runs/50005083644) completed successfully for commit `5f76b28907d01f37fffaf644d3d23054062298ad`. This verifies the checks in that workflow only; it does not establish production lead delivery or deployment health.  
**Implemented scope under review:** Static marketing pages, downloadable resources, Cloudflare Pages Functions contact endpoint and D1-backed lead persistence.  
**Remaining production verification:** Exercise lead capture, D1 persistence and notification delivery with controlled test data; confirm the deployed build and rollback procedure.

The portfolio [evaluation standard](https://github.com/lx-obsidian-labs/lx-obsidian-labs/blob/main/PORTFOLIO_EVALUATION.md) separates maturity from engineering quality. Planned features do not reduce the engineering assessment.

> **Architecture:** Static HTML/CSS/JavaScript, custom Node.js build, Cloudflare Pages Functions and D1. CI targets `master`; actual production deployment configuration remains independently verifiable.

## Homepage preview

Live capture of the deployed portal homepage ([lxobsidianportal.co.za](https://www.lxobsidianportal.co.za), 30 December 2026):

![LX Obsidian Labs portal homepage](docs/assets/portal-homepage.jpg)

## Project goals

- Present LX Obsidian Labs and its engineering services
- Help visitors explore software products and case studies
- Provide clear paths for business enquiries
- Maintain responsive, accessible and secure user experiences

These are project objectives, not assertions that every capability has been tested.

## Local development

Use Node.js 22. Run `npm ci`, `npm test`, `npm run build`, then `npx wrangler pages dev dist` for a built-output preview. Never publish production environment variables. Migration scripts require reconciliation before use.

## Engineering and release checklist

- [ ] Confirm architecture, framework and runtime versions
- [ ] Document routes, integrations and content ownership
- [ ] Verify all contact and conversion forms end-to-end
- [ ] Check mobile responsiveness and keyboard accessibility
- [ ] Run lint, build and automated tests
- [ ] Audit third-party packages and exposed credentials
- [ ] Confirm Cloudflare deployment configuration and rollback procedure
- [ ] Record performance evidence and screenshots
- [ ] Document deployment ownership and third-party attribution

## Inspectable engineering evidence

- [Build and verification workflow](.github/workflows/verify.yml)
- [Contact API behavior tests](tests/contact-api.test.cjs)
- [Release and link-integrity checks](scripts/verify.js)
- [Engineering case study](docs/ENGINEERING_CASE_STUDY.md)

Run `npm ci`, `npm test` and `npm run build` locally using Node.js 22, as configured in GitHub Actions. The contact tests cover origin, content type, malformed input, validation, unavailable storage, failed writes, honeypot behavior and successful persistence using a mocked D1 binding. The passing workflow and production delivery are separate claims.

## Maintainer

**LX Obsidian Labs** — Nathan Vilane

[Engineering portfolio](https://github.com/lx-obsidian-labs) · [Contact](mailto:info@lxobsidianportal.co.za)

## Maintainer documentation

- [Maintainer and continuity guide](docs/MAINTAINER_GUIDE.md)
- [Contact API reference](docs/CONTACT_API_REFERENCE.md)
- [LX Obsidian Labs documentation standard](docs/DOCUMENTATION_STANDARD.md)
- [System architecture and request flows](docs/ARCHITECTURE.md)
- [Product API reference](docs/PRODUCT_API_REFERENCE.md)
- [Security review and release risks](docs/SECURITY_REVIEW.md)
- [Release evidence and acceptance gates](docs/RELEASE_EVIDENCE.md)
- [Database recovery and migration readiness](docs/DATABASE_RECOVERY.md)

## License

Licensed under the [MIT License](LICENSE).
