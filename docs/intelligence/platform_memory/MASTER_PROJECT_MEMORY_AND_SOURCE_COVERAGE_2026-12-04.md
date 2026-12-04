# Master Project Memory and Source Coverage Index

**Date:** 2026-12-04  
**Status:** Sanitized engineering memory derived from available user-provided project materials; not a complete account-history export  
**Canonical owner:** `BobIvans/studious-pancake` for RepoIntel / Web3 evidence  
**Execution counterpart:** `BobIvans/miniature-infrence`  
**Companion build branch:** `BobIvans/miniature-infrence:feat/cloud-command-center-master-2026-12-04`

## 1. Purpose

This document preserves the user's cross-session product intent in English so future coding agents can retrieve the same requirements without relying on one conversation.

It is a curated engineering index, not a raw conversation dump. It does not claim that every ChatGPT conversation, message, attachment, browser history item, video or voice recording has been imported. The original source material must remain immutable and privately stored; this public repository contains only sanitized technical requirements, source inventory metadata and integration contracts.

## 2. Current controlling architecture decision

The current controlling decision is **cloud-hosted, browser-only AI Command Center**.

- The user's computer is the browser client by default.
- All required persistent memory, source data, code execution, agents, browser sessions, inference routing, GPU supervision, project state and user-facing state live in cloud infrastructure.
- No local app, local agent, extension, native messaging host, local Docker, local database, local model server or local checkout is a required product dependency.
- Default PC/IDE control means remote cloud workspace, remote browser and remote desktop sessions.
- Full control of the user's personal PC is optional and requires a separately approved device connector. It cannot be silently provided by a normal browser tab.
- The web interface opens in one ordinary tab, defaults to a dark/black theme and allows the user to change theme and accent colors.
- Existing docs or PRs that describe local-first / loopback / local Docker as mandatory are historical implementation candidates, not controlling product requirements.

## 3. Canonical project ideas and future capability catalogue

These are normalized requirements, not claims that the features already work.

### A. One web operating shell

1. One browser-based command center for agents, memory, repositories, compute, media, workflows and Web3 research.
2. Mission Control, Agent Graph, Agent Inspector, Repository Explorer, Function Explorer, Browser Research, Compute/GPU, Model Registry, History/Replay, Cost/Budget, permissions and STOP controls.
3. User-configurable dark/black theme and accent palette.
4. Remote VS Code-compatible editor, terminal, file tree, diff and test panel.
5. Cloud workspaces must be disposable, isolated and accessible from the browser without local setup.

### B. Persistent intelligence library

6. Import authorized exports from ChatGPT, DeepSeek, Grok, Gemini, Claude, Telegram, documents, audio and video.
7. Support approved OAuth / official APIs only where available; do not assume hidden account-history access.
8. Preserve original source text/media, timestamps, IDs, authorship where available, attachments, hashes, source URL and extraction provenance.
9. Create English canonical concept titles, glossary vocabulary, tags, aliases and semantic relations.
10. Preserve the original language and text as an immutable source; English is a separate normalized derivative, not a destructive replacement.
11. Build searchable Mind Cards linked to exact original messages, files, transcript segments and media timestamps.
12. Support merge/split/rename/link actions on concepts with a full audit history.
13. Use progressive retrieval: compact summary first, exact files/functions and raw source evidence only when needed.
14. Plan for terabyte-scale growth through private object storage, content hashes, deduplication, partitioning, retention, incremental indexes, quotas and bounded retrieval; do not put raw video or full archives in Git.

### C. Repository and function intelligence

15. Map each repository into projects, packages, modules, symbols, functions, callers, dependencies, schemas, tests, PRs and runtime paths.
16. For every function record: purpose/problem, owner, inputs, outputs, dependencies, permissions, source path, exact commit SHA, tests, callers, usage and known failures.
17. Distinguish implemented, test-only, simulated, documented-only, runtime-observed, qualified, blocked and retired states.
18. Let the user select a function, module or goal and create a SHA-bound task contract.
19. Preserve a reusable function → problem → tool index; link to existing Studious #719 rather than creating a duplicate catalogue.

### D. AI-to-AI agent swarm

20. ChatGPT can act as Master Architect / independent reviewer through a supported authenticated interface; DeepSeek can act as strategic planner/director; execution is owned by the cloud orchestrator.
21. Each task receives a context capsule with mission, exact repo SHA, relevant source references, decisions, owned paths, budget, permissions and acceptance tests.
22. Use C0 mission, C1 working context, C2 implementation evidence and C3 complete provenance retrieval levels.
23. Agents work in isolated remote workspaces, with individual identities, run IDs, budgets, leases, heartbeats, cancellation and event streams.
24. Every result returns a patch, source SHA, logs, tests, evaluator receipt, cost/usage and unresolved blocker.
25. Agents may propose new tools, integrations and skills, but cannot activate or authorize their own permissions.
26. Build an Agent Graph and individual inspector showing actual work, not decorative simulated agents.
27. Start with a bounded wave of independent workstreams; expand simultaneous model workers only after throughput, quality, cost and isolation have been measured.
28. Improve functions and agent prompts based on accepted outcomes, regression rates, rework and cost per accepted task.

### E. Integrations, media and voice

29. Build a typed integration/function registry with schemas, auth scopes, permissions, risk classes, budgets, timeouts, retries, idempotency and audit receipts.
30. Expose approved tool functions through authenticated APIs and MCP-compatible interfaces.
31. Provide deterministic workflows for multi-step operations; let AI select an approved workflow rather than generating arbitrary privileged actions.
32. Support explicit user-selected tab/window/screen capture, optional microphone and only the audio tracks actually provided by the browser.
33. Capture agent-side remote terminal, browser, tool, file, test and task events as work evidence.
34. Store original video/audio privately; create timestamped transcripts, frame references, English technical notes and source manifests.
35. Provide visible recording state, pause/stop/revoke, consent, redaction, retention and deletion. No hidden all-tab recording, cookie/session extraction or account scraping.

### F. Compute and Web3

36. Provide a remote Inference Factory with model/provider registry, task routing, GPU health, exclusive leases, usage, latency, throughput, benchmark and cost receipts.
37. The current planning context names one MI300X 192 GB and a previously recorded $100 AMD Developer Cloud credit target; this is not proof of a currently online/rented/qualified node.
38. Keep one benchmark/engine lease per physical GPU. API/CPU tasks may run independently.
39. Studious remains owner of Web3 RepoIntel, market evidence, strategy research, flash-capital traces and evidence-linked strategy catalogue.
40. First Web3 phase is read-only research, exact-state evidence, unsigned builds, simulations, replay and paper/shadow. No automatic borrowing, wallet signing, transaction sending, spending or deployment.

### G. Product, collaboration and economics

41. Preserve future options for usage accounting, approved Web3 payments, skill sharing, collaboration and voluntary compute contribution.
42. Never pool third-party API keys, paid quotas, residential IPs or devices without their owners' explicit permission.
43. Keep private user know-how private; public repo files contain only information intentionally suitable for public release.

## 4. Canonical ownership and cross-repository contract

| Domain | Owner | Interface |
|---|---|---|
| Web UI, missions, worker orchestration, context consumer, Inference Factory | Miniature | Authenticated APIs, event streams, agent/task contracts |
| RepoIntel graph, source map and Web3 strategy/evidence | Studious | Read-only RepoIntel query backend and SHA-bound context capsules |
| AI/browser extension experiments and legacy selected-page capture | SCE | Optional reusable patterns; not required local runtime |
| Public source files and imported histories | Private cloud archive, not Git | Immutable objects + source manifests + import receipts |

Important existing Studious work:
- PR #703 proposes read-only RepoIntel MCP expansion; exact current merged/runtime status must be refreshed before use.
- PR #717 contains Web3 strategy research / data trace MCP operations; it explicitly distinguishes runtime-observed from docs/configured/tested.
- PR #719 provides a function → problem → tool navigation index; use as a canonical index, not proof that each function is runtime-available.
- PR #723 exports SHA-bound context capsules from a fresh RepoIntel graph; export is not proof of a current graph build, MCP connectivity in every client or successful Miniature consumption.

Do not duplicate the RepoIntel graph, semantic index, event ledger, scheduler or function catalogue in Miniature.

## 5. Available source inventory (ChatGPT Library scan on 2026-12-04)

A recursive Library metadata listing returned **29 artifacts**. This is an inventory of currently visible Library files, not a count of conversations/messages and not proof that each item's full bytes were ingested into this repository.

| ID | Name | Bytes | Created (UTC) | Type |
|---|---|---:|---|---|
| LIB-001 | Screenshot Capture - 2026-12-04 - 14-09-48.png | 61,882 | 2026-12-04 12:09:48 | image |
| LIB-002 | Pasted text(20261204-114921).txt | 69,100 | 2026-12-04 11:49:18 | text |
| LIB-003 | Pasted markdown(2).md | 257,571 | 2026-12-03 08:12:57 | markdown |
| LIB-004 | Screenshot Capture - 2026-12-03 - 10-07-13.png | 311,491 | 2026-12-03 08:07:16 | image |
| LIB-005 | STUDIOUS_PANCAKE_MASTER_STRATEGY_AND_AGENT_EXECUTION_BRIEF_RU.md | 45,644 | 2026-12-03 07:37:59 | markdown |
| LIB-006 | Pasted text(20261203-072637).txt | 257,286 | 2026-12-03 07:26:36 | text |
| LIB-007 | image.png | 302,505 | 2026-12-03 06:31:16 | image |
| LIB-008 | Screenshot Capture - 2026-12-01 - 04-54-52.png | 227,995 | 2026-12-01 02:54:56 | image |
| LIB-009 | Screenshot Capture - 2026-12-01 - 04-44-20.png | 117,967 | 2026-12-01 02:44:24 | image |
| LIB-010 | Pasted text(20261201-024154).txt | 29,824 | 2026-12-01 02:41:53 | text |
| LIB-011 | Pasted text(10).txt | 12,259 | 2026-11-29 22:26:49 | text |
| LIB-012 | Pasted text(9).txt | 66,776 | 2026-11-29 12:03:03 | text |
| LIB-013 | Pasted text(8).txt | 19,537 | 2026-11-29 12:02:38 | text |
| LIB-014 | Pasted text (2).txt | 111,308 | 2026-11-28 21:08:18 | text |
| LIB-015 | Pasted text(7).txt | 114,127 | 2026-11-28 21:06:46 | text |
| LIB-016 | Pasted text(6).txt | 36,925 | 2026-11-26 21:19:40 | text |
| LIB-017 | Pasted text(5).txt | 28,009 | 2026-11-25 14:49:03 | text |
| LIB-018 | Pasted text(4).txt | 111,308 | 2026-11-25 14:19:01 | text |
| LIB-019 | Pasted text(3).txt | 18,688 | 2026-11-22 18:37:59 | text |
| LIB-020 | Pasted text(2).txt | 47,200 | 2026-11-22 10:41:28 | text |
| LIB-021 | Pasted markdown(1).md | 29,859 | 2026-11-21 15:00:13 | markdown |
| LIB-022 | Pasted markdown.md | 73,110 | 2026-11-21 13:52:27 | markdown |
| LIB-023 | Pasted text(1).txt | 40,951 | 2026-11-21 09:05:32 | text |
| LIB-024 | CODEX_TRIGGER_RU.txt | 3,067 | 2026-11-15 01:23:42 | text |
| LIB-025 | pre_api_route_qualification_codex_pack_ru.zip | 18,195 | 2026-11-15 01:23:40 | archive |
| LIB-026 | Pasted text.txt | 33,089 | 2026-11-15 01:06:33 | text |
| LIB-027 | FLASHLOAN_CODEX_PR_PACK_RU.md | 66,707 | 2026-11-15 00:38:11 | markdown |
| LIB-028 | flashloan_codex_integration_pack_ru.zip | 37,782 | 2026-11-15 00:38:09 | archive |
| LIB-029 | studious-pancake-main (16).zip | 10,341,537 | 2026-11-15 00:12:50 | repository snapshot archive |

### Inventory truth

- 29 is the number of visible Library artifacts on the scan, not 29 full conversations.
- Several items may be overlapping copies, snapshots, screenshots or derived packs.
- Exact content hashes for all 29 items have not been independently computed in this scan.
- No archive/message-level expected-vs-imported reconciliation has been completed for this inventory.
- The two large pasted text sources from Dec 3/4 contain useful prior product/engineering requirements, but are still source materials, not proof that all underlying conversations were exported.
- Earlier audit evidence recorded 485 source-artifact records across 10 archives and 10 history dossiers / 19 representations, with zero complete server transcripts confirmed and total unique conversation count unknown. Keep that status until a new full export is reconciled.

## 6. Required history import and completeness protocol

For every future source import, produce an immutable receipt with:

- source/provider/account identity (never the secret credential);
- archive SHA-256, byte length, file manifest and export date;
- expected and imported conversation/message/record counts, when the provider exposes them;
- stable IDs, edit/reply/thread relationships and time range;
- expected/available/imported/unsupported attachments and media;
- duplicate counts, parse errors, rejected items, skipped bytes and reasons;
- source language, normalized English derivative, parser/model/version and extraction confidence;
- privacy/redaction result and storage retention;
- final status: `COMPLETE`, `PARTIAL`, `BLOCKED` or `UNKNOWN_SCOPE`.

`COMPLETE` is permitted only relative to the exact source archive and only when every expected record/attachment is accounted for. If the provider export may itself be partial, mark `UNKNOWN_SCOPE`; do not claim complete account history.

### One Click Context reassessment gate

Do not make One Click Context the canonical full-history importer. First obtain the next official export or authorized source bundle, ingest it into private storage, reconcile the source manifest and expected/imported counts, verify attachment coverage, and enumerate all omissions. Only then reassess OCC as a secondary selected-page capture tool. A browser DOM collector cannot prove access to unloaded/private server-side history.

## 7. Privacy and storage policy

The GitHub repository is public. Do not commit raw private chats, personal/financial details, credentials, cookies, voice recordings, video recordings, private keys or account exports.

Public Git may contain:
- sanitized engineering intent and decisions;
- schema and importer contracts;
- source inventory metadata that does not expose private content;
- hashes and abstract provenance receipts;
- public technical references and task status.

Private cloud object storage must contain authorized original archives and media, with tenant access controls and encryption. Derived English summaries and concept cards must reference the private source IDs without exposing source content publicly.

## 8. Required English vocabulary model

Every concept should have:
- `concept_id`;
- canonical English title and description;
- English tags and aliases;
- original-language labels and spellings;
- links to source record IDs and exact spans/timecodes;
- extracted vs inferred classification;
- confidence and review state;
- function/tool/task links where applicable.

The user may write in Russian or another language. The system preserves it and creates English canonical vocabulary for cross-agent retrieval. Never discard the original wording or its language metadata.

## 9. Next implementation dependencies

1. Miniature Cloud Agent Shell: hosted auth, task/worker control, remote workspaces, event stream, tool registry and web UI.
2. Studious RepoIntel freshness: verify graph build SHA, generation, coverage, parser version and usable MCP connection independently.
3. SHA-bound capsule bridge: fresh Studious context producer → Miniature verifier/consumer → task-scoped agent.
4. Private archive storage and import receipt: no public Git raw-history dump.
5. Two real cloud coding workers: separate workspaces, live event stream, bounded tools and independent evaluation.
6. Media ingestion: explicit selected-tab/mic/session recording, chunked private uploads and transcript indexing.
7. Inference/GPU connection: remote MI300X health and measured model qualification.
8. Function self-improvement: measure accepted task outcomes and propose/evaluate tool or workflow upgrades.

This document is a source-preserving index and engineering contract. It does not itself implement these services or certify that any agent, GPU, importer or capture pipeline is live.
