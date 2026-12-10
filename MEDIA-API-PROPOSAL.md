**BAREBONES PROJECTS®**  
`CULTURE BY CONCEPT`

# BareBones Media API v0.1 — proposed architecture

Status: proposal only, not deployed. Working name: BareMedia. Centralize visual identity and delivery, not every art-production operation. Keep GitHub images checked into each repository as an offline and reproducible fallback.

## Proposed components

- GitHub central repository for brand tokens, design templates, social links, versioned renderer, tests and assets.
- Cloudflare Worker as public read-only asset gateway and authenticated generation-request API.
- R2 public-delivery bucket (access through Worker), separate private originals and draft assets. Use Cloudflare caching and immutable content/version URLs.
- GitHub Actions or a dedicated Python renderer for deterministic typography, GIFs, PNGs, social cards and asset checks. Use Blender/Unreal rendering workers for their own jobs; do not attempt heavy rendering inside the HTTP gateway.
- Cloudflare Images optional for resizing and web optimization of supported formats; test animated formats and retain original GIFs when needed. AI-assisted image generation/upscaling optional, with identity-preservation, review and approval gates. Do not automatically replace approved art.
- BareMark optional integration: public proof records and hashes, isolated from private vault originals and secrets. Do not claim download or screenshot prevention.

## Draft endpoints

| Method | Path | Access / purpose |
|---|---|---|
| GET | `/v1/brand` | Public tokens and approved identity |
| GET | `/v1/socials` | Public approved social link manifest |
| GET | `/v1/assets/{id}/{version}/{filename}` | Public approved immutable assets |
| GET | `/v1/projects/{slug}/manifest` | Public published assets and SHA-256 |
| POST | `/v1/render-jobs` | Authenticated, validated preset-based request; returns 202 and job ID |
| GET | `/v1/render-jobs/{id}` | Authenticated, owner-scoped status |
| POST | `/v1/assets/{id}/publish` | Authorized reviewer approves and publishes exact version |

Render request fields: project slug, template ID, preset, source asset ID (not arbitrary external URLs), brand revision. Outputs: immutable asset ID, version, MIME type, dimensions, digest, provenance, approval state and publication status. Enforce size and job limits, role-based access, no secrets in public manifests, no private data in public image URLs, input validation, rate limiting, idempotency and explicit approval. Keep originals, drafts and public assets separate. No remote deployment or account changes in this release.

## Delivery phases

1. Centralize the existing brand generator and templates. Keep repo-local assets, test all exports and publish a manifest.
2. Deploy read-only gateway and R2 publishing with versioned URLs, cache policy, and rollback to a prior asset version.
3. Add authenticated rendering requests, CI integration, social preview cards, web variants, and optional BareMark proof integration.
4. Add controlled AI enhancement jobs only where meaningful. Check identity, composition, dimensions, artifacting and provenance before publishing.

## Official references

- https://developers.cloudflare.com/r2/get-started/workers-api/
- https://developers.cloudflare.com/images/optimization/transformations/url/
- https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-readmes

---

**BAREBONES PROJECTS®**  
`CULTURE BY CONCEPT`

© 2026 BareBones Projects®. All rights reserved. Client logos, brand marks, and featured project deliverables remain the property of their respective owners.
