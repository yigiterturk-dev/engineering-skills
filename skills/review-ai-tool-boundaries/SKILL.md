---
name: review-ai-tool-boundaries
description: Review AI and agent systems for prompt injection, untrusted-content handling, excessive tool authority, data exfiltration, unsafe confirmation design, memory poisoning, secret exposure, and weak output validation. Use for LLM apps, tool-using agents, RAG pipelines, browser agents, MCP integrations, or AI feature launch reviews.
---

# AI Tool Boundary Review

Treat model output as untrusted and authority as an explicit capability.

## Workflow

1. Map system instructions, users, retrieved content, external pages/files, memory, tools, credentials, approvals, and data destinations.
2. Run `python3 scripts/scan_ai_boundaries.py <repo> --format markdown`.
3. Trace representative flows from untrusted input to tool invocation and external side effects.
4. Evaluate instruction/data separation, capability scope, confirmation timing, argument validation, egress controls, result handling, memory writes, and audit logs using [references/ai-trust-model.md](references/ai-trust-model.md).
5. Test adversarial cases only within authorized systems and with reversible actions.
6. Rank findings by reachable authority and data sensitivity, not prompt cleverness.

## Output

Include trust-boundary map, tool capability matrix, confirmed paths, candidate hotspots, required confirmations, data-egress risks, abuse cases, and regression evals. Never paste live secrets into prompts or tests, and do not perform real harmful side effects during evaluation.
