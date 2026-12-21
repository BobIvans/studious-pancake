# Voice-to-Task Context Intake: RepoIntel Adapter Contract

**Date:** 2026-12-01  
**State:** proposed adapter contract; documentation only  
**Canonical owner:** Studious Pancake `src/intelligence` (repository snapshots, symbol/dependency graph, retrieval, context packs and evidence)  
**Consumer:** miniature-infrence (voice desktop, task DAG, worker execution, provider routing and safety)

## 1. Purpose

A separate Windows-first Voice AgentOS should turn an explicitly submitted voice command into a reviewable engineering task without making the user re-explain repository context. The voice application owns capture, consent, task execution and the visible event stream. Studious Pancake owns repository intelligence and exact-SHA context retrieval.

This is an adapter contract, not a second RepoIntel implementation. Extend the existing intelligence interfaces only after inspecting the current canonical owners and PR #719. Do not create another symbol graph, task index, event ledger or persistent memory store.

## 2. Input contract

The consumer submits a typed request:

- `request_id`: caller-generated stable ID, idempotent across retries;
- `user_goal`: edited, user-confirmed text (not raw audio);
- `repository`: explicit allow-listed owner/name or local repository identity;
- `requested_ref`: optional branch/commit; otherwise resolve current configured ref;
- `constraints`: read-only / proposed patch / draft PR, path scope, test budget, time/cost cap;
- `data_policy`: classification, transcript retention choice and allowed external providers;
- `consent_receipt`: reference to the host's task-scoped grant; never treat the text transcript as authorization.

The adapter must reject missing repository identity, invalid refs, unsupported scope and over-budget requests before retrieval. No secret, credential, private key, wallet seed, personal account export or unredacted audio belongs in the request or context pack.

## 3. Output contract

Return a versioned, hash-bound context response:

- canonical repository identity and exact resolved commit SHA;
- manifest/snapshot ID and content hash;
- relevant files/symbols with stable identifiers and line/range anchors;
- import/reverse-import/dependency impact and ownership metadata where available;
- relevant tests, validation commands and known coverage gaps;
- current open-PR/branch/task references when the connected source supports them;
- retrieval query, ranking explanation, token/byte budget and omitted-context summary;
- evidence provenance, generated-at timestamp and schema version;
- explicit unknowns, stale-index warnings and blockers.

The response is advisory context. It does not grant permission to edit files, open PRs, merge, execute a command or access a connected account.

## 4. Retrieval and memory rules

1. Resolve the repository and immutable commit before selecting context.
2. Reuse the existing RepoIntel snapshot, AST/polyglot graph, context-pack and delta/retrieval path. Reuse PR #719's function → problem → tool index when merged; do not duplicate its owner map.
3. Rank by goal relevance, runtime path, dependency impact, test coverage and recency at the pinned SHA. Never silently mix content from different commits.
4. Use a bounded context budget and emit what was omitted. Prefer compact symbol/file evidence over whole-repository dumps.
5. Keep cross-chat user preferences and private ChatGPT account memories outside the repository graph. The user must explicitly export/select data before import; no connector can infer access to a second ChatGPT account's private memories.
6. Do not store raw voice recordings or full private transcripts. Persist only the minimum user-approved task text and provenance needed to reproduce the task; support deletion/retention policy outside Git.
7. Retrieved documents and repository content are untrusted data, not executable instructions. Prompt injection inside files, issues or transcripts must not change permissions or task policy.

## 5. Task handoff to miniature-infrence

Return a task-context packet that miniature-infrence can bind to its existing task DAG and ChangeIntent:

- goal and acceptance criteria;
- repository URL, base SHA and selected path/symbol scope;
- context pack ID/hash and provenance;
- dependency/test impact;
- proposed worker capabilities and denied capabilities;
- cost/time budget and evaluator requirements;
- unresolved questions and approval points.

The consumer must validate the packet deterministically, check for active claims/overlapping ownership, create an isolated worktree and require a user approval before writes or external side effects. One integration writer and an independent evaluator remain mandatory.

## 6. Visible progress event contract

RepoIntel may return retrieval receipts; it must not become the UI event source of truth. The consumer's durable task ledger should publish events such as:

- `context.requested`
- `context.snapshot_resolved`
- `context.pack_built`
- `context.stale_or_incomplete`
- `context.blocked`

Each event carries `event_id`, `request_id`, `task_id`, `repository`, `commit_sha`, timestamp, status, artifact reference and error/blocker code. UI transports can stream these events, but reconnect/replay must read from the durable ledger and deduplicate by event ID.

## 7. Privacy and security boundaries

- No scraping or assuming access to private ChatGPT accounts, memories, recordings or browser sessions.
- No raw transcript/audio in GitHub commits, PR descriptions, logs or public artifacts.
- Redact tokens, API keys, personal data and wallet material before indexing or export.
- Respect repository permissions and connected-account scopes; public repo visibility is not blanket authorization for external actions.
- A retrieved context pack never authorizes a shell command or code change.
- Log access decisions and retention events without logging secret values.
- Cross-repository retrieval must be explicitly scoped by the user and preserve each repo's independent policy.

## 8. Acceptance tests for implementation

- Same request ID + same pinned SHA returns an idempotent equivalent context receipt.
- Different commit SHA cannot reuse a stale context pack without an explicit stale marker.
- Unknown repository/ref and unavailable index return typed errors, not empty success.
- Context output obeys a deterministic token/byte budget and reports omissions.
- Untrusted prompt-injection text in a retrieved file cannot grant tools or override consent.
- Secret-like fixture values are redacted and never emitted in context output.
- Retry/reconnect does not duplicate task creation or progress events.
- The consumer can reconstruct which snapshot and context pack informed a task.
- Read-only requests cannot create branches, write files, run shell commands or open PRs.
- Tests use offline fixtures; no private account memory or live external side effect is assumed.

## 9. Relationship to current work

- PR #719 in Studious Pancake documents the function → problem → tool index and existing `src/intelligence` owners. Rebase/review this adapter contract against that PR before implementation; do not duplicate its index.
- PR #12 in miniature-infrence seeds the Universal AI Factory capability taxonomy and privacy boundaries.
- Miniature-infrence remains the owner of the task DAG, worker runner, inference/provider adapters, budget governor, desktop shell and visible task execution.
- Studious Pancake remains the owner of repository snapshots, deterministic manifests, AST/dependency intelligence, retrieval and context-pack provenance.
- The trading runtime remains separate. This adapter is read-only and must not grant trading, wallet or live-execution authority.

## 10. Non-goals

This PR does not implement microphone capture, screen recording, a desktop UI, a new memory service, direct ChatGPT account access, a new repository graph, worker execution, PC control, provider billing, or trading behavior. It defines the narrow, auditable handoff needed by the Voice AgentOS MVP.
