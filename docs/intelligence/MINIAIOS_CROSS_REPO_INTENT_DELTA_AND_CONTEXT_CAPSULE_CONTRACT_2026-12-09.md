# MiniAIOS — cross-repository intelligence and agent execution contract

**Date:** 9 December 2026  
**Status:** architecture proposal / documentation only. This is not a claim that the full stack is implemented or that RepoIntel is connected to every client.

## One-sentence definition

**MiniAIOS is the agentic application shell inside Miniature**: it turns a user's permitted intent into a bounded, durable, observable and independently verified task, using source-linked knowledge supplied by Studious Pancake RepoIntel and other approved sources.

It is not a new operating-system kernel, another agent framework, a second knowledge graph, or a duplicate memory database.

## Canonical boundaries

| Responsibility | Canonical owner | Contract |
|---|---|---|
| Repository inventory, source SHA, symbols, dependencies, code graph and source coverage | Studious Pancake RepoIntel | Read-only graph producer; no execution authority |
| Web3 strategy/source/provider evidence | Studious Pancake strategy intelligence | Read-only domain catalogue and evidence traces |
| Intent identity, source/topic/idea/decision lineage | Studious Pancake intelligence plane, once the owning PR chain is merged | Append-only source occurrences; typed canonical entities and relations |
| Context capsule export | Studious Pancake universal data plane / export CLI | Exact source SHA, graph generation, task-conditioned references and checksum |
| User workspace, prompt manager and app shell | Miniature | User-facing interface and permissions |
| Context compilation and token budgeting | Miniature | Consume approved capsules; retrieve only what the task needs |
| Task DAG, durable workers, scheduler and tool runtime | Miniature | Execution, checkpoints, budget controls and human approvals |
| Universal Goal Evaluator and model/agent benchmark harness | Miniature, consuming Studious evidence | Estimate, run, independently verify and report |
| Creator functions, model/compute routing and marketplace | Miniature | Versioned capability contracts, policy and execution receipts |

**Do not clone an owner across repositories.** Studious emits evidence/context; Miniature consumes it and executes approved tasks. Neither repo may infer authority from a graph edge, a capsule, a PR description or an LLM-generated summary.

## Verified baseline and operational truth (9 December 2026)

- Studious main commit: d0f4f61e09229b774e6db67273b624fce404dd93.
- Main tree SHA: 5363234d26589364c12153747289bd209a1b1bf6 (3,763 paths; recursive tree response was not truncated).
- src/mega_context_wave3.py exists on main at blob b690ae28be612f4f538087b36f9a583ead04fc4a. It contains a deterministic local repository/context builder and typed in-memory KnowledgeWorkbench / EvidenceWorkspace structures. That is not proof of the RepoIntel graph/MCP/index described below.
- PR #684 (deterministic repo graph + task_context / expand_context), #700 (polyglot graph and full-tree coverage), #703 (read-only MCP) and #717 (Web3 strategy MCP) were open and unmerged when checked. #700 and #703 are stacked on unmerged parents.
- PR #723 (context capsule CLI) was open and Draft, based on the #703 branch; it requires an already-built fresh graph and deliberately does not build one implicitly.
- PR #709 (evidence-backed verification selection) and #713 (performance diagnostics / fault-injection causality) were open and unmerged.
- PR #731 (agent memory consumer contract) was closed but merged_at was null; its agent-context documents were absent from the current main tree. Treat its owner split and memory rules as prior design evidence, not merged-main implementation.
- This ChatGPT conversation did not expose a RepoIntel MCP server or its query tools. GitHub/source retrieval was used as the fallback; no repo_overview, task_context, expand_context, strategy_research or web3_data_trace invocation is claimed.

### The three graph states must remain independent

| State | Verified position |
|---|---|
| GRAPH_IMPLEMENTED | PARTIAL / BRANCH-ONLY — graph and MCP code are present in open PR branches #684/#700/#703, not in current main. |
| GRAPH_BUILT_AND_CURRENT | NOT VERIFIED — available build receipts refer to older base SHA 0a0c8ad9…; no successful indexed artifact for current main SHA d0f4f61e… was verified here. |
| MCP_CONNECTED_AND_USABLE_IN_THIS_CHAT | NO — those tool names are not exposed in this ChatGPT conversation. |

Old graph counts, CI results and receipts must not be copied forward as evidence for the current SHA. Before a production context handoff, rebase/merge the graph chain, build at the exact current SHA, verify coverage/parser support/provenance, run real queries, and bind all returned refs to that generation.

## The intelligence pipeline

Authorized capture → immutable source → episode → typed intent → novelty delta → canonical identity → task candidate → bounded execution → independent evidence → reconciliation.

### L0–L3 memory / context layers

- **L0 — Archive:** immutable original bytes or content-addressed object; source ID, timestamp, author, source locator, permission/purpose, retention policy, SHA-256 and capture-quality status. Do not overwrite or deduplicate away an occurrence.
- **L1 — Episodes:** source chronology, conversation turns, browser captures, imports, file versions, code changes and execution events.
- **L2 — Canonical knowledge:** topic/idea/decision/function/task identity, typed claims, evidence, contradictions, aliases, supersession and temporal evolution.
- **L3 — Working Context:** task-conditioned delta, minimum sufficient evidence, source pointers, known constraints, unknowns and token budget. Load originals only when a specific question requires them.

### Capture and provenance

1. Capture only after an explicit user action or configured, purpose-limited source permission.
2. Store the source and occurrence receipt before novelty ranking. Novelty controls priority, never whether an authorized source is retained.
3. Segment with format-aware offsets: message IDs, document spans, code symbols, timestamps or selected text offsets.
4. Redact secrets and enforce visibility / retention / cloud-export policy before external model processing.
5. Every derived object inherits parent source policy. Revocation/withdrawal must invalidate derived retrieval eligibility according to the policy contract.

### IntentFrame

Minimum typed fields:
- subject, action, object;
- constraints, permissions, prohibited_actions;
- desired_outcome, acceptance_criteria;
- scope, time_horizon, priority;
- dependencies, required_evidence, source_spans;
- confidence, claim_class, coverage_status.

A new formulation is not automatically a new idea. Compare structured fields, source spans, temporal order and evidence—not embedding similarity alone.

### Delta classification

Reuse the existing intended identity vocabulary; do not mint a competing resolver:

EXACT_DUPLICATE → NORMALISED_DUPLICATE → NEAR_DUPLICATE → RELATED_EXTENSION → CONFLICT → SUPERSEDES → REOPENED → UNRELATED

Rules:
- Preserve every source occurrence, including repeated statements that add new constraints, examples, evidence, corrections or changed priorities.
- Keep prior versions and conflicting claims addressable.
- Never silently promote an LLM guess into a canonical merge.
- High-impact or ambiguous merges require independent adjudication.
- New tasks link to existing task IDs when a current owner exists; create a task only for a genuinely uncovered action.

### Separate truth dimensions

Do not collapse these into one lifecycle badge:
- CAPTURED
- DISTILLED
- INDEXED
- RECONCILED
- IMPLEMENTED
- RUNTIME_VERIFIED

Track coverage independently (COMPLETE, PARTIAL, UNKNOWN_COVERAGE) and claim class independently (DECLARED, OBSERVED, DERIVED, REPRODUCED). A feature can be captured and indexed while not reconciled; implemented code may still lack runtime proof.

## Cross-repository handoff contract

Studious produces a read-only context capsule. Miniature independently verifies and consumes it.

Required capsule envelope:
- schema_version, capsule_id, created_at;
- repository_full_name, resolved_ref, repository_sha;
- graph_generation, indexed_sha, freshness, coverage_summary;
- parser_support, unsupported_paths, excluded_paths;
- task_query, budget, selected source/symbol/task references;
- each source reference with path, line/span, blob SHA and evidence kind;
- omissions, unknowns, retrieval stages and ranking reasons;
- content_sha256 / pack_sha256 over canonical serialization.

Consumer acceptance sequence:
1. Recompute the capsule hash.
2. Verify repository SHA and expected ref; reject stale or unbound sources.
3. Verify graph indexed_sha equals repository_sha and generation status is FRESH.
4. Check coverage, parser support, exclusions and omissions.
5. Verify every cited blob/span still exists at the claimed SHA.
6. Apply Miniature's source permission and task budget.
7. Emit an immutable ContextReceipt containing accepted/rejected refs, budget use and reasons.
8. Do not execute actions merely because the capsule suggests them.

If the graph is stale/unavailable, return a structured STALE / UNAVAILABLE result and use a clearly labelled direct-source fallback. Never silently mix graph generations.

## Browser, ChatGPT and desktop capture contract

A shared chat URL is a **locator**, not proof of access, completeness or permission.

Supported patterns to design and verify:
- Official user export/import for conversation archives.
- Miniature Prompt Manager: the user enters and submits the prompt inside Miniature; retain that exact user-supplied message with a receipt.
- Selected-text capture after a user gesture and temporary active-tab permission.
- Site-specific optional host permissions, granted by the user for an explicit purpose.
- One-shot clipboard import initiated by the user.
- Android/iOS share sheet or OS share extension.
- A local Chromium companion may show a small "Save selected content" affordance, but only after explicit user gesture and scoped permission.

Prohibited design assumptions:
- hidden ChatGPT DOM scraping or automated extraction from the consumer UI;
- keylogging, global keystroke monitoring, permanent clipboard watchers or silent full-tab surveillance;
- treating a pasted/private chat URL as a capability token;
- reading all sites simply because one site was allowed;
- bypassing site terms, authentication, browser security boundaries or OS permission prompts.

The capture UI can be transparent and small, but must be discoverable, keyboard/screen-reader accessible, clearly indicate what is captured, and expose pause/revoke/delete controls. A cursor gesture is a UX affordance, not blanket permission.

## MiniAIOS layers

1. **Surface layer:** web/PWA, browser companion, desktop shell, mobile app, voice and share target.
2. **Consent & policy broker:** scopes, purpose, source visibility, expiration, revocation and human approvals.
3. **Intent & context plane:** immutable-source references, intent frames, novelty deltas, context capsules.
4. **Goal / task plane:** GoalSpec, dependency DAG, plan estimate, schedule, checkpoints and deadlines.
5. **Execution plane:** approved functions, durable workers, idempotent tool executor, loop governor and isolation.
6. **Cognitive / compute router:** choose deterministic code, one model, multiple models or multi-agent work based on task value, evidence and budget.
7. **Evaluation plane:** independent verifier, golden sets, safety tests, benchmark receipts and post-run reconciliation.
8. **Supply / economic plane:** provider capabilities, compute entitlements, usage billing, creator rewards and accepted-outcome receipts.
9. **Observability plane:** structured source/task/run/artifact IDs, OpenTelemetry-compatible traces, cost, latency, failures and data lineage.

This is a logical system boundary, not a requirement to build nine services. Keep a small number of canonical owners and deploy modularly until load justifies separation.

## Existing work to reuse — no duplicate IDs or owners

- Studious PR #684 → #685 → #686 → #700 → #702 → #703: graph, retrieval, query service and MCP stack (currently unmerged).
- Studious PR #723: SHA-bound context-capsule export CLI (currently Draft and stacked on #703).
- Studious PR #720–#722: voice intake, two-repo shell handoff and read-only industrial handoff contracts (currently Draft/open).
- Studious PR #709: evidence-backed test selection (currently open/unmerged).
- Studious PR #713: runtime diagnostics and causality tiers (currently open/unmerged).
- Studious PR #717: strategy research and Web3 data trace (currently open/unmerged).
- Studious src/mega_context_wave3.py and tests: inspect before extending context/evidence functions; do not infer full RepoIntel readiness from this local workbench.
- Miniature's existing Context Flightdeck, task DAG, workers, policy, router and evaluation owners: use the canonical Miniature implementation rather than creating replacements.

## Proposed acceptance gates

- Every source has immutable ID, hash, locator, timestamp, permission and coverage status.
- No source occurrence is deleted by deduplication.
- Bilingual and mixed-language intents retain exact source spans.
- Stale graph/index is rejected.
- No unapproved tool action is triggered by a context pack.
- Every task handoff names the owner, dependencies, expected evidence and test command.
- "Implemented" requires exact code SHA and tests; "runtime verified" requires a run receipt bound to code, config, environment and independent evidence.
- A task/goal can be blocked or unknown; missing evidence is never treated as zero cost, zero failure or success.

## Non-claims

- This document does not say RepoIntel MCP is connected to this ChatGPT session.
- It does not claim that the RepoIntel graph is on current main or indexed at current main SHA.
- It does not claim full coverage of any prior conversation or export.
- It does not claim that MiniAIOS, browser capture, an intent compiler or a universal evaluator are fully implemented or runtime verified.
- It does not authorize hidden monitoring, data export, network access, code execution, spending, trading, public submissions or automatic repository mutation.
