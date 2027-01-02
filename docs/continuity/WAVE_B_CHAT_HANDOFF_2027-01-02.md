# Studious Pancake — Chat Continuity & Next Research Handoff

**Snapshot date:** 2027-01-02  
**Repository:** `BobIvans/studious-pancake`  
**Main at snapshot:** `97ba74187562c40a017dc0234a8f3c97192418f8`  
**Purpose:** Preserve the decisions, current delivery state, safety boundaries, and next investigation priorities from the Jan 1–2, 2027 ChatGPT work so a fresh chat can continue without reconstructing the context.

> This is a point-in-time handoff, not a claim that every open PR or CI run is complete. Always refresh GitHub state before acting.

## 1. Product and engineering aim

Build a reliable, evidence-first flashloan research and paper-shadow system around the existing canonical owners in this repository. The system should discover and evaluate candidate opportunities, establish source and asset identity, assess capital and financing constraints, audit builder conformance, run exact offline simulation, and produce replayable, independently verifiable evidence.

The intended outcome is **better research quality and explainable paper decisions**, not a second execution stack. The work should strengthen the existing engine by adding provenance, freshness, anomaly detection, capital feasibility, and lifecycle evidence without duplicating core owners.

## 2. Non-negotiable safety and architecture boundaries

- Keep this work read-only, offline, and paper/shadow-only unless a separately approved scope explicitly changes that.
- `live_enabled=false`, `sign_enabled=false`, `send_enabled=false`, `execution_authority=NONE`.
- No wallet access, private keys, signing, transaction sending, live flashloan execution, or provider activation.
- No GCP deployment, VM/bucket creation, staging publish, paid spend, or credit consumption as part of this work.
- Do not add a second scheduler, graph, quote engine, lender registry, amount solver, simulation engine, market database, capital ledger, or paper-shadow lifecycle owner.
- Prefer typed contracts, deterministic fixtures, SHA-bound evidence, idempotent replay, explicit freshness, and independent evaluators.
- Do not merge old or unrelated PRs simply to clear the queue. Inspect their base/head, dependencies, tests, and explicit human-approval notes first.

## 3. Completed work in this delivery sequence

### Wave A — merged
- **#741** — dependency/security remediation and fail-closed audit policy.
- **#738** — private safe-idle GCP VPS foundation and pull-based release design.
- **#739** — protected digest-pinned staging release workflow.
- **#740** — owner-only typed GitHub ChatOps gateway.

### Wave B — merged
- **#742** — read-only Market Fabric evidence adapter, reusing existing market/source owners and carrying provenance, producer SHA, watermarks/freshness, corrections and retractions.
- **#743** — sender-free flashloan research workflow evidence contract.

The PR #743 merge was verified after the current CI completed successfully. Its merge commit was `97ba74187562c40a017dc0234a8f3c97192418f8`, which was the main SHA at the time this note was created.

## 4. Current open work and debt

### PR #745 — current follow-up to #743
**Title:** `fix(research): preserve rejected workflow outcomes and validate evidence sequences`  
**Branch:** `fix/research-workflow-rejection-semantics-2027-01-02`  
**State at document creation:** Open / Draft while checks were running. **Follow-up update (2027-01-02): MERGED** after all exact-head checks completed successfully and review threads were empty. Merge commit: `6727bf482e5599cd361ce5433e6c3520c6f19bb8`.

Scope:
- Preserve `REJECTED` as a distinct workflow result instead of collapsing it into `BLOCKED`.
- Reject strings/bytes where a sequence of IDs is required.
- Reject malformed/unhashable members with typed workflow errors rather than leaking Python `TypeError`.
- Add focused regression tests for rejection and malformed task/receipt sequence fields.

**Completed:** PR #745 was marked ready and squash-merged only after all required checks passed on head `5b4c8137653f6b614ff14baad6e480dd60097cf0`.

### Issue #744 — Pillow advisory exception
**Title:** Remove temporary Pillow GHSA exception before 2027-01-09.  
A temporary exception exists for `Pillow 13.0.0` / `GHSA-rr9w-vmjp-9cg9`, with an expiry gate. The intended debt closure is to confirm a fixed upstream release, update every affected direct pin and hash-locked profile, regenerate/verify hashes, remove the exception, and pass the full audit. Do not extend or broaden the exception. Do not assume a release tag or hash without verifying it from authoritative upstream metadata.

### Issue #734 — main research orchestration opportunity
**Title:** `feat(agents): orchestrate AI flashloan research and paper-shadow evidence`.

The issue proposes an agent-assisted workflow over existing canonical owners:
- Asset identity / dynamic universe and market/source catalogue.
- Research economic graph, correlation evidence and financing/capital readers.
- Canonical quote/economic sizing owners.
- Unsigned builder conformance and instruction firewall.
- Exact sender-free simulation.
- Existing durable paper-shadow lifecycle.
- RepoIntel source capsules and a typed task packet from Miniature Inference.
- Independent evaluation and SHA-bound read-only export.

Agent roles may include researcher, identity/state reader, capital reader, builder auditor, simulation analyst, paper operator, independent evaluator and coordinator. These should be logical roles over existing services, not new autonomous authorities.

**Recommended implementation approach:** split into small, independently testable PRs. Start with a typed task/evidence packet adapter that references canonical owners, then add a deterministic stage coordinator/evaluator, then paper-shadow integration. Do not attempt to implement the entire agent pipeline in one PR.

## 5. Existing nearby work — inspect before duplicating

The repository already has substantial open work. Search current GitHub state before starting another PR.

- **#706 / OCA-W10:** real paper/shadow runtime event capture. Old base and explicit human-approval caution; do not merge or modify casually. Review this before adding event capture or lifecycle instrumentation.
- **#728 / #729:** read-only Market Fabric export contract and implementation issue. Avoid duplicating the #742 Market Fabric adapter.
- **#734:** agent orchestration and paper-shadow evidence; primary next functional direction.
- **#735:** separate Solana perpetuals long/short research and paper-shadow engine. Keep it separate from atomic flashloan semantics.
- Other existing OCA work includes RepoIntel retrieval/graph, strategy intelligence, provider capability/data requirements, temporal ontology, and read-only MCP. Reuse these instead of creating parallel systems.
- Current open PR inventory included several RepoIntel, OCA, Windows hardening, and intelligence PRs. Refresh status and dependency relationships before selecting any follow-up.

## 6. Recommended next deep dives — priority order

### P0 — Finish current PR and security debt
1. Complete #745 checks and merge if green.
2. Resolve #744 before its 2027-01-09 expiry by verifying upstream advisory status, all lockfile surfaces, and reproducible hash updates.
3. Refresh the dependency graph and CI state after each merge; avoid stale-head merges.

### P1 — Design the #734 evidence orchestration boundary
Answer these questions before implementation:
- What is the canonical typed task packet schema, and which fields are references rather than copied data?
- How does every stage receipt bind to task ID, stage ID, input digest, producer commit SHA, source watermark, timestamp, and artifact digest?
- What are the exact distinctions between `BLOCKED`, `REJECTED`, `STALE`, `INCOMPLETE`, `ACCEPTED`, and `PAPER_NO_TRADE`?
- Which canonical owner is authoritative for each field (asset identity, quote, capital, builder, simulation, paper lifecycle)?
- How are retries, duplicate receipts, out-of-order receipts, corrections/retractions, and replay handled deterministically?
- How can a clean-checkout evaluator independently verify a result without trusting the coordinator?
- What is the minimum useful first PR that adds no duplicate engine or scheduler?

### P1 — Market-data anomaly and evidence quality
Deepen the anomaly taxonomy before writing scoring logic:
- Stale or delayed source watermarks; clock skew and timestamp regressions.
- Missing intervals, cursor gaps, duplicated events and out-of-order delivery.
- Conflicting sources, divergent quotes, abnormal spread/depth/price impact.
- Liquidity and reserve changes, pool-state discontinuities, fee changes.
- Token identity/decimal/metadata mismatches and wrapped/native asset confusion.
- Reorgs, corrections, retractions and source revisions.
- Provider/API throttling, partial responses, schema drift and degraded source health.

For each anomaly define: source evidence, detection rule, severity, confidence, freshness window, affected strategies, fail-closed behaviour, recovery condition, and audit record. Start with deterministic typed flags and evidence; avoid a black-box score as the sole gate.

### P1 — Capital and financing feasibility
Map each financing source and capital reader to canonical data owners. Investigate capacity, available liquidity, borrow fee, utilization, asset/chain support, callback/repayment constraints, source freshness and failure modes. Keep financing evidence distinct from route profitability and from any permission to execute.

### P2 — Builder and exact simulation conformance
Deepen the boundary between quote, unsigned instruction construction, instruction firewall, simulation, and paper outcome. Verify that every simulation input is bound to the exact quote/source snapshot and builder version. Define how simulation failures, compute-budget changes, account-state drift, blockhash freshness and instruction mismatches are represented without enabling a sender.

### P2 — Paper-shadow lifecycle and independent evaluation
Reuse the existing lifecycle owner. Study crash recovery, idempotency, durable state transitions, duplicate/replayed events, terminal-state rules and evidence export. Define a clean-checkout evaluator that can reproduce the paper decision from fixtures and SHA-bound evidence.

### P3 — Research intelligence and provider coverage
Only after the above boundaries are sound, assess additional DEX/aggregator/lender coverage. Rank integrations by programmable read access, data quality, stable identifiers, source freshness, historical coverage, rate limits, and testability. Avoid integration count as a success metric.

## 7. Definition of done for the next implementation PRs

A PR is ready for merge only when:
- Scope is narrow and maps to an existing issue/owner.
- No duplicate canonical service or authority is introduced.
- Typed contracts reject malformed inputs deterministically.
- Tests cover happy path, missing/stale/conflicting evidence, duplicate/replay, rejection, and fail-closed behaviour as applicable.
- All outputs bind to producer SHA and relevant input/source digests.
- A clean-checkout test/evaluator can independently validate fixtures.
- All required CI and domain gates pass on the exact current head SHA.
- Review threads are resolved or empty.
- No live, signer, sender, wallet, cloud deployment, or paid-spend capability is introduced.

## 8. Suggested short trigger for a fresh ChatGPT chat

Paste this exact text:

> Continue the Studious Pancake Wave B debt-closure and evidence-first flashloan research work. First read `docs/continuity/WAVE_B_CHAT_HANDOFF_2027-01-02.md`, then refresh GitHub main, PR #745, issue #744, issue #734, and related open PRs before acting. Finish #745 only after all exact-head checks pass; close the Pillow advisory debt safely; then implement #734 in small PRs by reusing canonical owners. Deep-dive next into typed task/receipt semantics, market-data anomaly taxonomy, capital feasibility, exact simulation provenance, and paper-shadow replay. Keep everything offline/read-only/paper-only: no wallet, signer, sender, live transaction, provider activation, GCP deployment, or paid spend.

## 9. Operating principle

**Close debt before expanding surface area.** Every new capability should reduce uncertainty in the evidence chain, reuse an existing owner, and make the paper decision independently reproducible. Do not confuse a larger agent swarm or more integrations with progress unless evidence quality and failure handling improve.
