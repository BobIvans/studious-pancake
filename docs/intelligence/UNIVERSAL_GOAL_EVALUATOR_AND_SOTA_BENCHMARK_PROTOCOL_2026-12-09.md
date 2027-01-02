# Universal Goal Evaluator and SOTA Benchmark Protocol
## A shared evaluation contract for tasks, missions, agents, models and acquisition decisions

**Date:** 9 December 2026  
**Owner proposal:** Miniature evaluation plane; Studious supplies SHA-bound source and domain evidence.  
**Status:** design contract, not implemented product truth.

## 1. Goal

Build one evaluator that can answer, for any supported goal:
1. What does success mean in observable terms?
2. What evidence would prove success?
3. How many dependency-aware work steps are likely required?
4. Which steps are sequential, parallel, gated or dependent on an external party?
5. What is the likely time, token, compute, cash and human-review cost?
6. Which constraints could make the plan invalid or unsafe?
7. What has actually completed, what remains, and what is only claimed?
8. Did a new model, agent, framework or strategy materially improve outcomes over a pinned baseline?

"Universal" means one common contract and evidence grammar with domain-specific adapters. It does **not** mean one universal quality score or the same benchmark for coding, science, financial research, customer support and physical systems.

## 2. GoalSpec

Every evaluated objective must first become a typed GoalSpec.

Required fields:
- goal_id, goal_version, owner, created_at;
- objective, scope, out_of_scope;
- definition_of_done, acceptance_criteria;
- hard_constraints, permissions, safety_invariants;
- baseline_state, target_state, deadline (optional);
- required_evidence, independent_verifier;
- quality_dimensions, minimum_quality;
- budget: cash, token, compute, wall-time, tool-call, human-attention limits;
- risk_tolerance, uncertainties, external_dependencies;
- source_refs, decision_receipts, coverage_status.

Missing criteria are not silently inferred as permission. Unknown deadlines or cost inputs remain UNKNOWN.

## 3. GoalPlan and task DAG

Represent a plan as a directed acyclic graph of StepSpec records.

Each step includes:
- step_id, goal_id, action, expected_artifact;
- preconditions, dependencies, parallel_group;
- owner and required capability;
- estimated_duration_distribution;
- estimated_tokens, compute_units, cash_cost, human_minutes;
- external_wait_distribution;
- required_verification, rollback_or_recovery;
- status, blocker, evidence_refs.

Step classes:
- DISCOVERY
- DESIGN
- IMPLEMENTATION
- INTEGRATION
- VERIFICATION
- HUMAN_APPROVAL
- EXTERNAL_WAIT
- RELEASE
- POST_RELEASE_OBSERVATION

Do not count prompts or agent messages as meaningful work steps. A step is a work unit only when it has an input, owner, expected artifact and verifiable exit condition.

## 4. Step count and time estimation

The evaluator should produce:
- minimum plausible steps;
- expected steps by class;
- critical-path step count;
- sequential vs parallel work share;
- p50 / p80 / p95 completion-time estimates where historical data supports calibration;
- external waiting time separately from active work time;
- uncertainty range and main sensitivity drivers.

### Estimation method

1. Decompose the goal into evidence-bearing deliverables.
2. Resolve known dependencies from the task graph and repository source.
3. Estimate step duration using comparable historical episodes, not model intuition alone.
4. Add explicit human approvals, build/test cycles, review cycles, procurement, regulatory and external-response waits.
5. Calculate the critical path and parallelizable work.
6. Apply the observed coordination overhead for concurrent workers.
7. Re-estimate after each verified receipt and compare forecast against actual.

For a simple plan with total work W, serial fraction s, and n parallel workers, Amdahl's law gives an upper-bound speedup S(n)=1/(s+(1-s)/n) before coordination, queueing, retries and contention. Actual observed speedup must be measured and is lower whenever overhead is non-zero.

Do not say "10 agents = 10× faster". Multi-agent execution is selected only when expected critical-path reduction exceeds orchestration, context duplication, review and conflict cost.

### Cost model

Track at least:
- model input/output tokens and actual provider charge;
- tool/API calls, compute/GPU-seconds and storage/network;
- human review and remediation;
- external services, licensing and compliance;
- retries, rework, idle capacity and coordination;
- financial cost of delays or failed dependencies, when measurable.

The primary optimization target is not minimum tokens. It is the minimum expected total cost of an **accepted, safe and evidence-backed outcome**, subject to quality and completeness constraints.

## 5. Three evaluation stages

### A. Pre-run plan evaluation
- Is the goal well-formed?
- Are dependencies and required evidence known?
- Is the plan feasible under budget and permissions?
- Is there a smaller single-agent/deterministic path?
- Is multi-agent parallelism justified?
- Are major uncertainties and external waits exposed?

### B. In-run control
- Monitor actual spend, tokens, latency, attempts, retries and checkpoints.
- Enforce cancellation, recursion, loop, time and budget caps.
- Detect repeated actions and state drift.
- Trigger human approval for consequential or irreversible steps.
- Replan only from recorded changes; preserve old plan versions.

### C. Post-run independent verification
- Evaluate artifacts against the frozen GoalSpec.
- Run deterministic tests and domain validators.
- Use blinded human/independent judging for ambiguous quality.
- Verify source/code/config/test/run hashes.
- Record partial completion, failures, negative outcomes and missing evidence.
- Update estimates from actuals without rewriting historical receipts.

## 6. Evaluation dimensions

Use an appropriate subset, with explicit denominators and evidence:

| Dimension | Example metric | Rule |
|---|---|---|
| Outcome quality | task-specific rubric or correctness | Must be tied to the goal |
| Completeness | accepted requirements / total required | Missing requirements are not ignored |
| Constraint satisfaction | violated hard constraints | Hard constraint violation can veto a pass |
| Safety | policy/security violations and severity | Report as a separate gate |
| Provenance | claims with source/evidence references | Preserve UNKNOWN |
| Reproducibility | independent rerun success | Record environment and variance |
| Reliability | accepted runs / eligible runs | Include cancellations and failures |
| Latency | median / p90 / critical path | Use sample count |
| Cost | cost per accepted result | Include retries and human review |
| Rework | reopened or corrected artifacts | Attribute cause |
| Context efficiency | tokens per accepted task and relevant-source recall | Low tokens alone is not success |
| Robustness | perturbation / adversarial test performance | Use held-out cases |
| Adoption | retained active users / eligible cohort | Define cohort and period |
| Economic utility | incremental value net of cost and risk | Use reconciled cash, not vanity metrics |

Do not force all dimensions into a single weighted score. Publish a Pareto frontier and, where a composite is needed, declare weights and sensitivity analysis before the test.

## 7. Model / agent SOTA benchmark protocol

An SOTA claim is a comparison record, not a label.

Pin every experiment:
- model/provider and exact version identifier;
- API / SDK and runtime versions;
- prompt and system configuration hashes;
- toolset, permissions and sandbox;
- context corpus and retrieval generation;
- hardware, compute budget and concurrency;
- sampling/thinking settings;
- benchmark dataset/version, split and license;
- evaluation rubric, judge version and human adjudication;
- run timestamp, random seed (where applicable), costs and failure records.

Controls:
1. Same task cohort and held-out data.
2. Same allowed tools and access, or explicitly controlled tool variants.
3. Equal or transparently budgeted compute and time.
4. Multiple runs for stochastic systems.
5. Blind scoring where practical.
6. Independent verification for high-stakes claims.
7. Confidence intervals, effect sizes and per-task breakdowns.
8. Report model failures, refusals, timeouts and invalid outputs; never remove them silently.
9. Preregister hypotheses and promotion thresholds.
10. Publish negative results and regression tests.

### Benchmark families

- coding and repository change;
- multi-step tool use / browser workflows;
- memory and long-horizon task continuity;
- scientific workflow and reproducibility;
- structured data / reasoning;
- safety, prompt injection and tool authorization;
- multilingual intent identity and novelty;
- cost/latency/quality under budget;
- cross-provider handoff;
- goal planning and ETA calibration;
- domain-specific Web3 research and evidence (research-only, separate from execution qualification).

An evaluation result must name its supported domain. Do not promote a coding score into a claim of general intelligence.

## 8. Novelty-preserving memory benchmarks

Build an adjudicated RU/EN corpus with:
- exact and normalized duplicates;
- semantically close but materially different requirements;
- added limits, altered numbers, units and time horizons;
- negation and reversal;
- transliteration, code-switching and grammatical variation;
- conflicts, supersession, reopening and temporal evolution;
- separate implementations that use similar words;
- missing context and incomplete archives.

Metrics:
- source-occurrence recall;
- novelty-delta recall;
- false-merge rate;
- false-split rate;
- conflict detection precision/recall;
- temporal relation accuracy;
- source-span precision;
- provenance completeness;
- context tokens per accepted task;
- rework caused by lost constraints;
- end-to-end accepted-task cost and latency.

A deduplication system is unsafe if it lowers token usage by deleting a rare but critical constraint.

## 9. Promotion and evidence ladder

Suggested evidence states:

PROPOSED → SPECIFIED → BASELINED → EXPERIMENTED → REPRODUCED → INDEPENDENTLY_VERIFIED → PROMOTED

These states are not interchangeable with code implementation status. Each promotion requires:
- frozen GoalSpec and benchmark version;
- code/config/environment hashes;
- raw run receipts and denominators;
- positive and negative test results;
- independent review;
- no unresolved critical safety issue;
- a rollback path.

An agent cannot mark its own output INDEPENDENTLY_VERIFIED.

## 10. Existing Studious owners to reuse

At the 9 December 2026 GitHub fallback audit:
- #709 W18 verification selection was open/unmerged and had test-selection plus FlakyRegistry logic.
- #713 W20 performance diagnostics was open/unmerged and included sample-aware health, causal-evidence tiers, fault injection and replay requirements.
- #717 W4C strategy/Web3 research tools was open/unmerged and claimed seven read-only operations across a shared backend.
- #684/#700/#703 are the unmerged graph/MCP chain required for exact repository context.

This document should not duplicate these owners. Miniature owns the cross-domain GoalSpec, task DAG, cost/ETA orchestration and product-level evaluation experience; Studious contributes repository structure, strategy catalogues and domain-specific source receipts once its stack is merged and current.

## 11. Sonnet 5.5 comparison baseline

Anthropic's official Claude Sonnet 5.5 page states a 28 September 2026 release. As of this document date it is a relevant comparison candidate, not an intelligence threshold Miniature is known to exceed:
- https://www.anthropic.com/claude-sonnet-5-5
- https://platform.claude.com/docs/en/models/sonnet-5-5/overview

Any "more intelligent than Sonnet 5.5" statement requires a same-task, same-budget, same-tool, independently reproducible benchmark. Do not make the claim before such evidence exists.

## 12. Acceptance criteria

- Any supported goal can be compiled into a typed GoalSpec.
- DAG nodes have explicit expected artifacts and verifiable exit criteria.
- Step and ETA estimates include uncertainty, critical path and external waits.
- Estimates are calibrated against actual completed episodes.
- Spend and loop caps are enforced in the runtime, not merely described in prompts.
- Evaluations use pinned versions, held-out data and independent verification.
- Quality, safety, provenance, cost and latency remain separately visible.
- Incomplete evidence returns PARTIAL / UNKNOWN, never a fabricated pass.
- Existing Studious evidence owners are consumed through the verified capsule contract; no second graph or source catalog is created.
