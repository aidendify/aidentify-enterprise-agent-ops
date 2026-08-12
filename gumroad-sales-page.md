# Enterprise Agent Ops — Gumroad Sales Page

## Headline
**Run autonomous AI agents inside your firewall — governed, not guessed.**

## Subhead
The agentic productivity your teams already want — project management, code build/test,
attendance, logins, and daily reports — minus the shadow-AI security hole. Self-hosted.
SSO/RBAC. Immutable audit. Zero data egress. **$49 one-time.**

---

## Problem
Three in four employees using unsanctioned AI tools have already fed work data — customer
details, internal docs, legal and financial info, code — into personal cloud AI.
Your security team is right to block it. So your teams lose the productivity, or the data
leaks. There's no safe middle ground. (NTT DATA, 2026: privacy & data sovereignty are now the
top blockers to enterprise AI.)

## What's inside
A complete, self-hosted AI Agent Operations Platform:
- **Governance core** — SSO/RBAC, immutable HMAC-chained audit log, human-approval gates,
  least-privilege tool registry
- **5 ops agents** — attendance, daily reports, access/login tracker, project ops, build/test
- **Governed HTTP API** + Docker Compose + minimal admin dashboard
- **Security pack** — hardening checklist + threat model
- **Compliance pack** — SOC 2, ISO 27001, and GDPR control mappings + evidence templates
- **Admin runbook** + source code (MIT) + full docs

## Benefits
- 🔐 **Approved, not blocked** — full security posture your IT can approve
- 🚫 **Zero data egress by default** — models & tools resolve to in-network endpoints
- 📜 **Immutable audit log** — tamper-evident record of every action & approval (SOC2/ISO evidence)
- 🛑 **Human-in-the-loop** — high-risk actions wait for a real person
- ⚙️ **5 real ops workflows** — run attendance, reports, access, projects, build/test today
- 🧩 **Extensible** — add tools and agents to `config/tools.yaml` + `core/tools.py`

## Who it's for
- IT / DevOps / Engineering-Ops leads at security-conscious companies (fintech, health, legal,
  enterprise IT) that want agentic automation behind the firewall.
- Teams wasting hours on attendance, daily reports, logins, and manual project tracking.

## Who it's NOT for
- Anyone expecting a hosted SaaS (this is self-hosted by design — that's the point).
- Teams wanting a no-code chat UI as their first ASCII-art instead of a governed platform.
- Anyone expecting a SOC 2 certification *delivered* (we ship the control mapping + evidence
  templates; you run the audit).

## Price
**$49 one-time** (self-serve). Pro tier (multi-node orchestration, more compliance packs,
MCP gateway, full dashboard) planned. Pay once, self-host forever.

## FAQ
**Q: Do I need an LLM API key / cloud account?**
A: No. The core (audit, RBAC, gates, tools) runs fully without an external model. For agent
reasoning, point `LLM_BASE_URL` at an in-network OpenAI-compatible endpoint (vLLM, Ollama, a
private gateway). Zero cloud dependency.

**Q: Is this really secure enough for approval?**
A: It ships the controls IT asks for — SSO/RBAC, least-privilege tools, immutable audit,
human-approval gates, and data egress blocked by default. Then use the hardening checklist +
threat model + compliance mappings to close the rest. Your auditor still signs off; this gives
you a defensible starting point.

**Q: Does it include SOC 2 certification?**
A: No — no kit can. It includes SOC 2, ISO 27001, and GDPR **control mappings + evidence
templates** that map the platform's capabilities to the controls you'll need.

**Q: Is source included? Any license limits?**
A: Yes — full source, MIT license. Extend, rebrand, deploy to as many internal nodes as you like.

**Q: What about attendance / employee monitoring compliance?**
A: GDPR-residency guidance included. You're the controller; set lawful basis + DPIA and
configure retention per your policy. The audit log doubles as your art.30 processing record.

**Q: How long to deploy?**
A: Docker compose up → health green in minutes. ~30 minutes to wire SSO and first agent.

## Guarantee / human-in-loop
Self-hosted software means you hold the keys — there's no shutdown risk, no pricing drama, no
vendor lock. The approval-gate design puts a human in the loop for every high-risk action by
default. Source code is yours under MIT.