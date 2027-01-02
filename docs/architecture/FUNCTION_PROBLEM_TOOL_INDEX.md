# Function → Problem → Tool Index
## Cross-chat repository handoff

**Repository:** `BobIvans/studious-pancake`  
**Audit base:** `main` at `0a0c8ad9b58d866eab3e8dbac5e7b9d6c241fb54`  
**Created:** 2026-11-30  
**Purpose:** a compact map from capability/function families to the problem they solve, their canonical code owners, and the tool/interface used to reach them.

> **Interpretation:** this is a capability/module-level index, not a manually copied list of every private Python helper. Use the repository-intelligence scan in §3 to generate the exact function/class symbol list and import graph for the pinned commit. The code and the current capability manifest remain authoritative.

---

## 1. How to use this document

For every new task or coding-agent work package:

1. Fetch current `main`, record its exact SHA, and inspect open PRs before relying on this snapshot.
2. Find the closest capability row below.
3. Read the canonical owner modules and linked owner/strategy documents before proposing implementation.
4. Use the repository-intelligence scan (§3) to locate exact functions/classes, callers, reverse imports, related tests, and context around the existing implementation.
5. Choose **reuse → adapt → build** in that order. Build a new owner only when the current owners demonstrably do not cover the requirement.
6. Verify whether the function is actually imported by the supported composition root. A file existing, a class compiling, a fixture passing, or a CLI command existing does not prove runtime integration or execution readiness.

### Copy-ready instruction for another ChatGPT or coding-agent chat

> Read `docs/architecture/FUNCTION_PROBLEM_TOOL_INDEX.md` first. Treat it as a navigation map, not as current runtime truth. Fetch the latest `main` SHA and all relevant open PRs; use `src/intelligence` repo scan/context export to find the exact existing symbols and import paths for the requested capability. Map the task to its canonical owner, problem solved, user/operator tool surface, tests, and evidence status. Prefer reusing or adapting existing code. Do not create a second registry, graph, quote engine, solver, journal, capital ledger, authority, sender, or paper runtime. Clearly distinguish IN_MAIN, OPEN_PR, fixture-only, unbound, unqualified, research-only, blocked, and retired work.

---

## 2. Existing sources of truth and how they fit together

This file consolidates navigation; it does not replace these existing sources:

| Source | What it is authoritative/useful for |
|---|---|
| `AGENTS.md` | Repository-wide coding rules, reuse constraints, evidence boundaries, PR/merge policy and safety boundaries. Read first. |
| Root `README.md` | Product/runtime truth, supported launcher, safe-idle/paper-shadow boundary and current non-production limitations. |
| `config/capabilities.json` | Machine-readable runtime capability declarations. Check this before claiming a capability is enabled. |
| `docs/roadmap/agent-execution-master-2026-11-13/PROJECT_KNOWLEDGE_BASE_MAP.md` | Existing whole-project owner and workstream map. Useful navigation; refresh against latest main. |
| `docs/roadmap/agent-execution-master-2026-11-13/TASK_INDEX.md` and `MULTI_AGENT_EXECUTION_PLAN.md` | Workstream assignments, dependencies, isolated worktrees and parallel ownership rules. |
| `docs/roadmap/STUDIOUS_PANCAKE_MASTER_CODEX_EXECUTION_2026-11-13/CURRENT_REPO_OWNER_MAP.md` | Canonical responsibility boundaries and explicit non-duplication rules. |
| `docs/roadmap/STUDIOUS_PANCAKE_MASTER_CODEX_EXECUTION_2026-11-13/OWNER_INTERFACE_FREEZE.md` | Shared schemas/interfaces that parallel agents must not independently redefine. |
| `docs/roadmap/STUDIOUS_PANCAKE_MASTER_CODEX_EXECUTION_2026-11-13/STRATEGY_UNIVERSE_ATLAS.md` | Strategy-family taxonomy, related code owners and known proof gaps. |
| `docs/roadmap/STUDIOUS_PANCAKE_MASTER_CODEX_EXECUTION_2026-11-13/STRATEGY_CROSSWALK.json` | Machine-readable strategy-family → owner → status/missing-proof crosswalk. Reconcile statuses with current main and PRs. |
| `docs/roadmap/STUDIOUS_PANCAKE_MASTER_CODEX_EXECUTION_2026-11-13/MASTER00_IMPLEMENTATION_MATRIX.json` | Historical machine-readable implementation/status matrix. Its embedded audit SHA/date are older than this index's base; do not treat its statuses as current without refresh. |
| `docs/strategy-expansion/2026-11-14/` | Strategy research, acceptance matrices, archive reconciliation and work-package assignments. |

The old handoff documents were deliberately retained rather than copied here. This avoids creating multiple competing task indexes or architecture descriptions.

---

## 3. Exact function/class inventory and compressed context tool

The repository already has a local, deterministic repository-intelligence subsystem in `src/intelligence/`. It is the preferred way to generate an exact symbol inventory for a pinned codebase instead of keeping a huge, stale handwritten list.

### What it does

| Function | Problem solved | Main implementation |
|---|---|---|
| Pinned repository snapshot | Prevents analysis from silently mixing dirty working-tree files or different commits; snapshots Git objects by commit SHA. | `repo_snapshot.py`, `repo_manifest.py` |
| Secret/path/size exclusions and coverage gaps | Avoids copying likely secrets, symlinks, submodules and oversized blobs; reports content that could not be analyzed exactly. | `repo_snapshot.py`, `repo_coverage.py` |
| Python symbol extraction | Lists function, async-function and class names with exact byte ranges and source SHA-256. | `repo_source.py:analyze_source` |
| Import/dependency graph | Maps imports and reverse imports to show where code is used and what a change may affect. | `repo_source.py:build_import_graph`, `resolve_reverse_imports` |
| Logical grouping | Groups strongly connected modules and attaches likely tests/contracts for bounded review. | `repo_groups.py` |
| Change history/delta | Finds what changed between two pinned snapshots and supports change-focused review. | `repo_history.py` |
| Budgeted context export | Retrieves only the relevant files/byte ranges within a fixed context budget; supports resumable continuation. | `context_pack.py` |
| Context retrieval benchmark | Checks that retrieved ranges match the exact pinned bytes and remain within budget. | `context_benchmark.py` |
| Portable archive and recovery | Creates/verifies portable source archives and supports backed-up index recovery. | `context_archive.py`, `context_recovery.py` |
| Storage lifecycle | Measures disk budget, forecasts growth, creates exact Parquet projections/rollups and gates retention/pruning. | `storage_budget.py`, `parquet_compaction.py`, `rollups.py`, `retention_policy.py`, `prune.py`, `pressure_manager.py` |
| Reports and AI-assisted triage | Produces evidence-bound reports and advisory prioritization; Laya/AI decisions cannot authorize live actions or deletion. | `reports.py`, `strategy_report.py`, `laya_triage.py`, `triage_loop.py`, `laya_cache.py` |

### CLI commands

The module CLI is invoked as `python -m src.intelligence.cli` (it is not currently listed as a `pyproject.toml` console-script entry).

~~~bash
# Pin and scan a repository commit; builds symbol analyses, import graph and logical groups.
python -m src.intelligence.cli --state-root ./.local-intelligence repo scan --repo . --ref <COMMIT_SHA>

# Inspect exact-vs-missing/unsupported analysis coverage.
python -m src.intelligence.cli --state-root ./.local-intelligence repo coverage

# Export a bounded index/context pack (default mode is WHOLE_REPO_INDEXED).
python -m src.intelligence.cli --state-root ./.local-intelligence repo export --mode WHOLE_REPO_INDEXED --goal "flashloan strategy reuse" --budget-bytes 64000 --out ./.local-intelligence/export

# Focus on a connected implementation area or the tests affected by a seed module.
python -m src.intelligence.cli --state-root ./.local-intelligence repo export --mode INTERCONNECTED_FILES --seed src/strategy/multihop_solver.py --goal "route evaluation" --budget-bytes 64000 --out ./.local-intelligence/route-context
python -m src.intelligence.cli --state-root ./.local-intelligence repo export --mode TEST_IMPACT --seed src/strategy/multihop_solver.py --budget-bytes 64000 --out ./.local-intelligence/route-tests
~~~

Supported context modes in `src/intelligence/context_pack.py`:

- `WHOLE_REPO` / `WHOLE_REPO_INDEXED` — broad, indexed source context.
- `INTERCONNECTED_FILES` — modules connected to a seed through the import graph.
- `RUNTIME_PATH` — dependency path around a runtime seed.
- `TEST_IMPACT` — reverse-import/dependent files relevant to a seeded module.
- `TECH_DEBT` — bounded TODO/FIXME and source-analysis gaps.
- `DELTA` — affected dependents from changed paths between snapshots.

**Coverage limitation:** `repo_source.py` parses Python with the standard-library AST. Non-Python languages, unsupported encodings, syntax errors, excluded secrets, symlinks/submodules and oversized files are explicitly reported as gaps/statuses; they must not be silently called fully inventoried. The scan inspects pinned repository content and does not execute repository code.

---

## 4. Capability → problem → canonical owner → tool/interface map

**Tool/interface meanings:** “CLI” means an installed/operator command; “module API” means a Python library used by other modules or injected into a composition root; “MCP” means a Model Context Protocol wrapper. These are different layers. A Python module is not automatically a user-facing tool, and an existing CLI is not proof of end-to-end runtime wiring.

| Capability / function family | Problem it covers | Canonical implementation owners in main | Tool/interface to reach it | Reuse / truth rule |
|---|---|---|---|---|
| Product launcher and runtime inspection | Gives operators a supported way to inspect status, declared capabilities and paper/shadow operation without invoking legacy senders. | `src/cli_pr189.py`, `src/cli_entrypoint.py`, `src/application.py`, `src/capabilities.py`, `config/capabilities.json` | Installed `flashloan-bot status`, `flashloan-bot capabilities`, `flashloan-bot paper-shadow`; `flashloan-bot-healthcheck` is process liveness only. | Root README and capability manifest define supported behavior. Health/liveness is not market readiness. |
| Provider connection and external-contract management | Centralizes provider configuration/governance and pinned external API/SDK contract access. | `src/provider_governance/`, `src/external_contracts/`, `src/external_resources/`, `docs/external_contracts.yaml` | `flashloan-connections`, `flashloan-contracts`, `flashloan-external-resources` | Reuse shared credentials, quota, version and provenance owners; never add a parallel provider catalog. Never put secrets into docs or prompts. |
| Automation and release checks | Runs repository checks and emits release-evidence artifacts without granting execution authority. | `src/automation_cli_pr189.py`, `src/release_gate/`, `src/release/`, `src/production_qualification.py` | `flashloan-checks`, `flashloan-release-evidence` | A passing local check or release artifact does not authorize live trading or production promotion by itself. |
| Source ingestion, quotas and evidence admission | Collects bounded provider/RPC/WebSocket data, tracks freshness/errors/quotas and prevents ungoverned source reads. | `src/data_plane/`, `src/ingest/`, `src/market/streams.py`, `src/provider_governance/`, `src/qualification_campaign/`, `src/provider_governance/` | Module APIs; provider/governance CLI; campaign/replay tools. | Extend the existing source catalog, quota and evidence journal. Do not create another ingestion scheduler or raw evidence store. |
| Canonical asset identity and representation | Distinguishes the economic asset from chain-specific mint/type, wrapper, bridge or issuer representation. | `src/assets/resolution/`, `src/resources/asset_mint_registry_pr117.json`, `src/asset_mint_registry_pr117.py`, `src/research_economic_graph/registry.py` | AssetResolver/module API; used by discovery, strategy and route owners. | Never infer identity from ticker/symbol alone; do not create a second mint/alias registry. |
| Market/pool discovery and dynamic universe | Finds markets and assets across supported data sources, tracks discovery lifecycle and builds research candidates. | `src/market/discovery.py`, `src/market/source_catalog.py`, `src/discovery/dynamic_universe/`, `src/solana_parallel_radar/`, `src/gpr_sui_shadow/` | Module APIs, source adapters and offline campaign/replay tools. | Discovery is not exact identity, rooted state, quote or capacity. Verify application boot/composition wiring separately. |
| Direct venue state, DEX math and order books | Decodes venue-specific pool/tick/bin/book state and computes venue-specific liquidity/quote semantics. | `src/direct_venue/`, `src/providers/`, `src/providers/orderbook/`, `src/market/native_cpmm_capture.py`, `src/multichain/` | Internal venue/provider adapters and exact evaluators; offline fixture/replay suites. | Reuse venue-native decoders and pinned protocol contracts. Do not create a second universal DEX decoder or call fixture parity “live.” |
| Research graph and economic relationships | Represents canonical assets, markets, funding and relationships; expands candidate edges without collapsing different economic rights. | `src/research_economic_graph/`, `src/strategy/relation_generators/`, `src/strategy/arbitrage_graph.py`, `src/research/correlation_ledger/` | Module APIs; strategy and research consumers. | Reuse the canonical graph and relation generators. Do not add a competing graph, correlation database or pair registry. |
| Strategy detection, ranking and route search | Detects candidate opportunities, ranks them and produces bounded 2–5-hop/route shortlists. | `src/strategy/strategies.py`, `registry.py`, `detectors.py`, `ranker.py`, `arbitrage_graph.py`, `multihop_solver.py`, `src/strategies/stable_peg/` | Strategy registry/detector/solver module APIs; shadow workers and tests. | A shortlist or anomaly score is not an exact profitable route. Reuse existing strategies and exact evaluator seams. |
| Strategy evolution and mechanism research | Models issuer rights, staking queues, governance, incentives, asynchronous settlement, blockspace and new mechanisms for research. | `src/strategy_evolution/`, `src/mechanism_discovery/`, `src/research/`, `src/ai_advisory/` | Research/module APIs, manifests and offline experiments. | Treat these as research/advisory until the exact strategy, market, capital, build, simulation and paper gates prove otherwise. |
| Capital and lending capacity | Models lender/resource edges, reserve/bank state, borrow caps, fees, repayment constraints and provider qualification. | `src/economics/flash_capital_graph/`, `src/lending/`, `src/lending_indexer/`, `src/providers/marginfi/` | Financing ports/readers, lending module APIs, offline source/fixture verifiers. | Advertised liquidity, TVL or API maxima are not effective flash-borrow capacity. Reuse FlashCapitalGraph and typed unknown/blocker states. |
| Sizing, all-cost economics and financing plan | Evaluates discrete amount grids, non-monotonic capacity, fees, split flows, capital costs and financing plans. | `src/economics/non_monotonic_sizing.py`, `src/economics/exact_amounts.py`, `src/economics/split_flow.py`, `src/lending/financing.py`, `src/lending/financing_planner_adapter.py`, `src/planning/` | Module APIs; existing PR118 sizing and financing planner interfaces. | Re-quote each size; do not multiply one quote linearly or create another sizing/amount solver. |
| Quote/build identity and unsigned transaction construction | Prevents quote extrapolation and pool double counting, preserves exact resource identity, and assembles unsigned instructions/messages/PTBs. | `src/execution/quote_build_kernel.py`, `src/lending/unsigned_builders/`, `src/lending/agg03_financing_ports.py`, `src/execution/transaction_compiler.py` | Module APIs; builder/conformance and offline replay tools. | Reuse the frozen quote/build handoff and unsigned-plan contracts. BUILT_OFFLINE_UNQUALIFIED is not sendable. |
| Exact simulation and economic reconciliation | Validates the complete unsigned transaction against one coherent state and checks borrow/repay, postconditions and all costs. | `src/execution/exact_simulation.py`, `src/execution/transaction_simulator.py`, `src/execution/economic_reconciliation/`, `src/execution/reconciliation.py`, `src/execution/finalized_economic_ledger.py` | Simulation/reconciliation module APIs; offline and shadow validation suites. | A route, builder or partial simulation is not proof of atomic profitability. Keep exact state and evidence generations bound. |
| Paper/shadow campaigns and durable outcome lifecycle | Runs sender-free observations/candidates through qualification, records no-trade/negative outcomes and supports deterministic replay. | `src/paper_shadow/`, `src/canonical_paper/`, `src/qualification_campaign/`, `src/durability/`, `src/evidence/`, `src/persistence/` | `flashloan-bot paper-shadow`, campaign CLI/module API, offline replay/qualification tools. | Preserve no-trade outcomes and immutable receipts. Do not create another paper journal or synthetic fills. |
| Observability, audit and data lineage | Captures operations, metrics, health, event history, archives, provenance, redaction and replay evidence. | `src/observability/`, `src/data_lineage_pr140.py`, `src/inventory/`, `src/evidence/` | Internal module APIs; report/export/replay and audit CLIs. | Metrics and logs must derive from durable evidence; do not infer runtime performance or readiness from an empty dashboard. |
| Runtime orchestration, policy and release authority | Decides which capabilities may be composed, qualified, promoted or kept disabled; separates safe runtime from live authority. | `src/runtime/`, `src/runtime_authority.py`, `src/canonical_readiness.py`, `src/live_boundary/`, `src/security/`, `src/release_gate/`, `config/capabilities.json` | `flashloan-bot`, `flashloan-checks`, release-evidence CLI and module APIs. | One canonical authority path only. Environment flags, legacy imports or a successful build must not bypass policy. |

### Strategy-family navigation

The full strategy list is too wide to duplicate here. Use these canonical references and map each family to its shared owners before adding detectors:

- `STRATEGY_UNIVERSE_ATLAS.md` — taxonomy of core arbitrage, stablecoin/issuer, LST/LRT/NAV, wrappers/bridges, CLOB/AMM, vault/yield/maturity, lending/capital, events/governance/blockspace and reference-only signals.
- `STRATEGY_CROSSWALK.json` — machine-readable owner/status/missing-proof rows.
- `docs/strategy-expansion/2026-11-14/STRATEGY_CATALOG_AND_EXECUTION_CLASSES_RU.md` and its acceptance/research matrices — expanded catalogue and acceptance constraints.

Do not infer executability from catalogue inclusion. Keep LOCAL_ATOMIC, CONDITIONAL_HYPEREDGE, HEDGED_NON_ATOMIC, SIGNAL_ONLY and EXCLUDED classes distinct.

---

## 5. Installed tool surfaces on main

The installed console-script names are declared in `pyproject.toml`:

| Command | Main entrypoint | Intended problem area |
|---|---|---|
| `flashloan-bot` | `src.cli_pr189:main` | Supported product status, capability inspection and paper/shadow runtime. |
| `flashloan-bot-healthcheck` | `src.container_runtime:healthcheck_main` | Process liveness/healthcheck only. |
| `flashloan-connections` | `src.provider_governance.cli:main` | Provider connection/governance operations. |
| `flashloan-contracts` | `src.external_contracts.cli_pr189:main` | External protocol/API contract inspection and management. |
| `flashloan-checks` | `src.automation_cli_pr189:main` | Automation/repository checks. |
| `flashloan-release-evidence` | `src.release_gate.materialized_evidence:main` | Release-evidence materialization. |
| `flashloan-external-resources` | `src.external_resources.cli:main` | External resource/source management. |

The repository-intelligence interface is currently the Python module CLI `python -m src.intelligence.cli`, described in §3; it is not one of the installed `[project.scripts]` entries.

### MCP status (do not mix with main)

At this audit, the first-party MCP tool schemas below were described in **open PR #717**, not confirmed as merged into `main`:

- `strategy_research`: `catalog`, `context`, `compare`.
- `web3_data_trace`: `provider_trace`, `flash_capital_trace`, `operation_trace`, `performance_diagnostics`.

That PR describes seven operations sharing canonical QueryBackend/owners. Recheck PR #717 and current main before calling these available. Do not create parallel MCP schemas if the PR has since merged.

---

## 6. Status vocabulary — never collapse these states

Use repository-native evidence language. At minimum, distinguish:

| Status | Meaning |
|---|---|
| `IMPLEMENTED` / `IN_MAIN_VERIFIED` | Code exists in main and its stated offline verification passes at a named SHA; no production/live promotion implied. |
| `IMPLEMENTED_UNQUALIFIED` | Implementation/tests exist, but required exact state, provider, capital, builder, simulation or paper proof is missing. |
| `IMPLEMENTED_UNBOUND` | Implementation exists but is deliberately not wired into the supported runtime/composition path. |
| `OPEN_PR_NOT_IN_MAIN` | Exists only on a proposed PR branch until merged and reconciled. |
| `FIXTURE_ONLY` / `BUILT_OFFLINE_UNQUALIFIED` | Offline fixtures/builders only; not live evidence and not sendable. |
| `STUB` / `PLANNED` | Shell, placeholder or specified future work; not an implemented capability. |
| `RESEARCH_ONLY` / `SIGNAL_ONLY` | Research/advisory information; not an executable route. |
| `BLOCKED` | A typed blocker exists (authorization, exact source pin, external contract, license, state, credentials or other proof). |
| `RETIRED` / `EXCLUDED` | Must not be used or reintroduced without an explicit policy/design change. |

For runtime truth, read the current root README and `config/capabilities.json`. The README at the audit base explicitly says the repository is **not** a production-ready end-to-end arbitrage bot and live execution remains hard-denied. Do not upgrade this claim based on code presence, old reports, PR descriptions or this index.

---

## 7. Repository-level non-duplication rules

Before creating or downloading a function/library, check the following canonical owners:

- **Identity:** AssetResolver / asset registry.
- **Discovery:** DynamicUniverse / source catalog.
- **Relationships:** ResearchEconomicGraph / relation generators / CorrelationLedger.
- **Strategy:** existing strategy registry / arbitrage graph / multihop solver.
- **Sizing:** PR118 non-monotonic sizing and split-flow owner.
- **Capital:** FlashCapitalGraph / existing lending ports.
- **Quotes/builds:** quote-build kernel and unsigned-plan/builders.
- **Simulation:** ExactSimulationFinalizer / exact simulation and reconciliation.
- **Evidence/governance:** QPR/DIN, provider governance, durable evidence and replay.
- **Paper runtime:** canonical paper/shadow composition root and durable lifecycle.
- **Authority/sending:** single runtime authority and live boundary.

The owner map and interface-freeze document define the detailed boundaries. This index does not grant permission to add a parallel owner.

---

## 8. Update protocol

Update this file only when an audited change materially affects a capability family, canonical owner, CLI/MCP surface or status vocabulary. For each update:

1. Record the new main SHA and date.
2. Check merged PRs and all relevant open PRs.
3. Verify exact source paths and symbols in the repository-intelligence snapshot.
4. Verify composition-root imports and tests; identify gaps instead of assuming wiring.
5. Update only the affected rows and retain links to canonical detailed documents.
6. Keep PR-only items explicitly marked `OPEN_PR_NOT_IN_MAIN` until merged.

**This index is a navigation/handoff aid. Source code, current runtime configuration, evidence receipts and repository policy always outrank it.**
