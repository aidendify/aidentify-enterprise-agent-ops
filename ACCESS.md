# ACCESS — Enterprise Agent Ops

**Thank you for buying Enterprise Agent Ops.**

You received the full source pack (this repo / ZIP). Everything runs self-hosted —
no vendor lock-in, no cloud dependency, your data stays inside your network.

## What you got
- **Governed agent core** (`core/`) — audit, SSO/RBAC, approval gates, tool registry
- **5 ops agents** (`agents/`) — attendance, daily reports, access tracking, project ops, build/test
- **HTTP API** (`api/`) — governed FastAPI surface
- **Deployment kit** (`docker-compose.yml`, `.env.example`, `scripts/`)
- **Security** (`security/`) — hardening checklist + threat model
- **Compliance** (`compliance/`) — SOC2 / ISO 27001 / GDPR control mappings + evidence templates
- **Admin runbook** (`runbook/ADMIN_RUNBOOK.md`)

## Next steps (30 minutes)
1. `python3 scripts/demo.py` — see the governed-autonomy loop live.
2. `cp .env.example .env` — set `LLM_BASE_URL` to your **in-network** endpoint;
   keep `ALLOW_EGRESS=false`.
3. Wire real SSO: set `OIDC_ISSUER` / `SAML_IDP_METADATA_URL` in `.env` and swap the
   demo token path in `core/auth.py` for your IdP verifier.
4. Map your needs to the 5 agents or add tools to `config/tools.yaml` + `core/tools.py`.

## Upgrade path
- **Pro tier:** multi-node orchestration, more compliance packs (HIPAA), MCP tool
  gateway, and a full admin dashboard. Contact the store listing.

## Support
- Public GitHub issues on the linked repo.
- Docs: `runbook/ADMIN_RUNBOOK.md`.

## Legal
MIT license (see `LICENSE.md`). Compliance matrices support your own audit — they
are not a certification.
