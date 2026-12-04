# Agent Memory Consumer Contract

**Schema family:** agent-context-memory.v1  
**Owner split:** Studious domain context and source exports; Miniature execution, task recovery and agent-context consumption.

## 1. Purpose

Expose conversation-derived user intent and project context to authorized coding agents without copying the entire archive into every prompt.

This contract extends existing repository/context capsule behavior. It does not create a second scheduler, task ledger, RepoIntel graph or execution authority.

## 2. Core entities

- Source: a connector/export/device/web artifact, with source identity, owner, acquisition time, access policy and raw-object hash.
- Conversation: an immutable source conversation identity with provider, account scope, conversation ID and time coverage.
- Message: one immutable message occurrence with role, sequence, source ID, provider message ID when available, original text reference, language and hashes.
- Artifact: file, audio, video, screenshot, transcript, browser capture, patch, test log or other immutable object.
- Topic: a stable canonical theme with title, aliases, language variants and temporal relations.
- Idea: one semantically coherent proposal/requirement, linked to one or more original message occurrences.
- Decision: an explicit accepted/rejected/deferred decision with owner, time and evidence.
- Function: a code symbol/version bound to repository, commit, path, qualified symbol and signature.
- Task/Run/Receipt: execution entities owned by Miniature; do not duplicate them in Studious.
- Skill: a versioned reusable procedure with input/output, allowed tools, permissions and evaluation evidence.

## 3. Stable identity and classification

Every record needs a stable identifier and a schema version. Suggested IDs:

- SRC-... source
- CONV-... conversation
- MSG-... message occurrence
- ART-... immutable artifact
- TOP-... canonical topic
- IDEA-... idea
- DEC-... decision
- FUNC-... function version
- TASK-... task reference
- RUN-... execution
- SKILL-... reusable procedure

Each idea has one lifecycle classification:

- NEW — no sufficiently similar earlier idea found in available sources.
- EXISTING — source confirms an earlier canonical idea.
- REVIVAL — older idea is explicitly brought back into active work.
- EVOLUTION — earlier idea receives materially new constraints or capability.
- CONFLICT — sources disagree; keep both statements and link the contradiction.
- SUPERSEDED — a later explicit decision replaces an earlier one.
- UNKNOWN — historical coverage is insufficient to classify reliably.

Do not use a model's unverified semantic guess as the only evidence for a merge.

## 4. Deduplication rules

1. Preserve every original message occurrence. Never delete or overwrite a message because its idea is repeated.
2. Exact duplicate bytes may share one content-addressed blob, but each source occurrence retains its own MSG ID, source, timestamp, account, sequence and provenance.
3. Semantic duplicates create SAME_IDEA_AS or ALIAS_OF relations to a canonical IDEA ID. Keep all source links and original wording.
4. Topic consolidation creates a redirect/alias and a recorded merge event. Never silently delete a topic ID used by an earlier task or artifact.
5. Repeated words and phrases are not garbage. Keep original text and vocabulary/frequency evidence. Normalize only derived search terms and metadata.
6. Never merge code functions by title or semantic similarity. Function identity includes repository, exact commit, path, qualified symbol and signature. Different implementations and versions remain separate.
7. A function used by a task, skill, runtime or receipt remains addressable even when another function appears similar.
8. Tasks, decisions, approvals, failures and evaluation receipts are immutable events; deduplication may link repeated references but must not erase history.
9. A human or deterministic policy must approve ambiguous merges. Uncertainty stays UNKNOWN.

## 5. Bilingual capture with English agent vocabulary

- Preserve original message bytes/text and original language.
- Create an English normalized title, summary, tags, aliases and search projection.
- Store translations as derived records with their own model/version, timestamp and source-message reference.
- Never substitute translated text for the original.
- User-facing UI may be Russian or configurable; agent-facing schemas and canonical labels should be English.
- Preserve important quoted technical names and code identifiers exactly.

## 6. Temporal provenance

Every message/idea/topic relation should record:

- valid_from / valid_until when known;
- observed_at and imported_at;
- source artifact and source message IDs;
- confidence and derivation method;
- whether the claim is user-authored, assistant-derived, code-derived, tool-verified or externally sourced;
- current status and supersession/contradiction links.

Assistant-generated summaries must never be labelled as user-authored requirements.

## 7. Context retrieval interface

Miniature should consume a bounded memory context pack with:

- request/goal/task ID;
- repository and exact base SHA;
- selected topic and idea IDs;
- selected message/source IDs;
- normalized English context;
- original-language excerpts where needed;
- relevant function and repository evidence refs;
- decisions, contradictions, blockers and open questions;
- source hashes and completeness status;
- explicit omissions and retrieval coverage;
- token/byte budget and expiry.

Retrieval should be hybrid: deterministic filters and exact IDs first, lexical/FTS search, repository graph relations, then optional semantic ranking. Strong Pro models are reserved for difficult synthesis, conflicting evidence and architecture decisions.

Every returned statement must retain a source pointer. No model may receive unrelated private memory by default.

## 8. Durable import and recovery

- Import is append-only and idempotent.
- Every source has a cursor, source identity, content hash and coverage manifest.
- Each batch is checkpointed; restart resumes from the last verified cursor.
- A parser/transcriber failure never deletes the original object.
- Unsupported media, inaccessible attachments and missing/deleted items remain explicit gaps.
- Recovery verifies object hashes before continuing.
- Re-importing the same export does not duplicate canonical blobs or erase distinct occurrence metadata.
- Context compaction creates versioned projections; it never replaces source messages.
- An import is COMPLETE only for a stated source, account, export version and coverage report.

## 9. Storage and scale

Git stores compact schemas, source manifests, human-approved topic/idea records, decisions, code, tests and small handoff documents.

Raw multi-terabyte chat, voice, video and browser archives belong in a content-addressed object store: local encrypted storage for the initial single-user MVP, with a future S3-compatible backend if needed. Store object hashes, sizes, media type, origin, retention policy and retrieval pointers in the database.

Do not place terabytes of raw conversation/audio/video data into Git history. Do not silently upload private archives to a cloud model or embedding service.

## 10. Permissions and privacy

- Every source declares owner, scope, permitted use, expiry and export policy.
- Provider account access must use official exports or user-approved OAuth scopes.
- Never request passwords, 2FA codes, cookies or recovery secrets in chat.
- Search/retrieval must respect per-source ACLs.
- Private ideas are private by default; collaboration sharing is separately granted by the owner.
- Screen, microphone, clipboard, browser and residential-network use must be explicit, bounded and stoppable.
- No hidden capture or third-party residential proxy use.

## 11. Studious-to-Miniature integration

- Studious remains owner of its Web3/flashloan domain graph and domain evidence.
- Its SHA-bound RepoIntel exporter remains the source for code context; consumer verifies pack digest, repository SHA and included file hashes.
- This user-intent ledger is a seed/history source, not a second runtime task database.
- Miniature owns task scheduling, execution sessions, worker events, budgets, leases, run checkpoints and evaluation receipts.
- Miniature should pin the exact Studious source/capsule revision when consuming memory/context.
- Existing PR #723 is Draft/unmerged at the time of authoring; verify its current head and merge status before using it as a production dependency.

## 12. Acceptance requirements

- Exact user message text can be retrieved by MSG ID.
- A topic returns all linked ideas and source-message occurrences.
- A semantic duplicate creates a relation/redirect but leaves all source messages intact.
- A repeated term remains searchable and its occurrences are not deleted.
- Similar function names at different files/commits stay separate.
- Reimport is idempotent and preserves source identity.
- Crash/restart resumes from verified checkpoints.
- Context packs include source links, exact SHA, gaps and omissions.
- Access-control tests reject unauthorized retrieval.
- Secret-redaction tests cover prompt, archive, embedding, logs and export paths.
- Tests prove no raw history object is lost when extraction/transcription fails.


## 13. Evidence-linked Type-2 decision review

Use a fast deterministic/low-cost ingestion path for routine data and a deliberate Type-2 review path only when uncertainty, conflict, privacy, irreversible merges or architectural/financial impact justify it.

### Fast path

1. Preserve the original source object and each source occurrence before extraction.
2. Compute content hashes, stable source/message/artifact IDs, timestamps and language metadata.
3. Parse structured formats deterministically where possible.
4. Extract candidate topics, ideas, decisions and data references in bounded batches.
5. Search exact IDs and metadata first; then lexical/BM25; then repository graph and optional semantic/vector retrieval.
6. Create candidate links/aliases without deleting or overwriting source records.
7. Emit a retrieval/ingestion receipt outside the model prompt.

### Type-2 adjudication path

Invoke a stronger deliberate review only when:
- two candidate ideas may be the same but their constraints differ;
- sources conflict or a decision appears superseded;
- a merge could hide a distinct function, implementation, dependency or use;
- a decision affects architecture, security, cost, permissions or Web3/financial operations;
- evidence freshness or source identity is uncertain;
- a retrieval answer is high-impact or the first evaluator rejects it.

The review must:
1. Retrieve the exact source occurrences and the existing candidate records.
2. Compare similarities and material differences, including constraints, date, scope, actor and implementation.
3. Identify supporting and contradicting evidence.
4. Separate user-authored facts, assistant-derived proposals, code/tool observations and external research.
5. Choose a typed outcome: `SAME_IDEA`, `RELATED_BUT_DISTINCT`, `EVOLUTION`, `REVIVAL`, `CONFLICT`, `SUPERSEDES`, or `UNRESOLVED`.
6. Use a separate verifier or evaluator for consequential/ambiguous outcomes.
7. Require human approval for destructive, privacy-sensitive or externally visible changes. Uncertainty remains `UNRESOLVED`; never force a merge.

Do not store hidden chain-of-thought or private model deliberation. Store a concise, inspectable decision receipt containing:
- decision ID and schema version;
- subject topic/idea/data/decision/function IDs;
- exact source occurrence IDs and immutable source hashes;
- candidate alternatives considered;
- evidence references and contradictions;
- outcome and confidence/calibration version;
- reviewer role, model/provider/version and policy version;
- concise user-readable rationale;
- author/time, approval status and reversal/supersession links.

This makes Type-2 checking auditable without treating a reasoning transcript as project memory.

## 14. SOTA retrieval patterns and local efficiency qualification

Current public vendor-published benchmarks are useful reference points, not proof that any one system will outperform this project's typed records.

### Reference results checked 2026-12-04

- Mem0's April 16, 2026 memory algorithm reports 92.5 on LoCoMo and 94.4 on LongMemEval with approximately 6.7–7.0K tokens per retrieval, compared with 25K+ tokens for full-context approaches in its described benchmark setup. Mem0 says the algorithm uses single-pass ADD-only extraction, entity linking and parallel semantic/keyword/entity retrieval. Its GitHub benchmark notes that the managed platform includes proprietary optimizations not necessarily present in the open-source SDK.
- Zep reports 94.7% on LoCoMo with 5,760 median context tokens and 90.2% on LongMemEval with 4,408 tokens. Its simpler auto-search mode reports 86.5% LoCoMo with 2,680 tokens, trading some accuracy for a smaller context.
- Anthropic's context-engineering cookbook distinguishes persistent memory, high-fidelity transcript compaction and clearing bulky re-fetchable tool results while retaining the tool-call record.

These benchmark results are provider-reported and use different model stacks, data settings and retrieval policies; they are not apples-to-apples rankings. Do not claim that a vendor result is faster or more accurate than the project's typed ledger until measured on the same corpus and hardware.

### Recommended implementation

Keep the typed source/topic/idea/decision/function ledger as the canonical semantic and provenance layer. Add retrieval optimization around it rather than replacing it:

- exact ID / hash / source-reference lookups;
- relational metadata and temporal filters;
- BM25/FTS keyword retrieval;
- entity linking and aliases;
- optional vector search for paraphrase recall;
- repository/function graph expansion;
- temporal validity and supersession handling;
- query-time reranking and bounded context packing;
- progressive retrieval from compact C0/C1 to evidence-rich C2/C3.

Use single-pass ADD-only ingestion for immutable facts and source occurrences. Build derived current-state projections with temporal relations; never overwrite the historical record.

Large tool outputs should remain in the artifact store and be re-fetched by reference when needed. Do not paste the same file dump, repository map, benchmark log or transcript into every subsequent model prompt.

### Required same-corpus comparison

Build an evaluation set from permitted sources, with a chronological holdout and gold source references. Include at least these query classes:
- exact message/source recall;
- topic → all linked ideas and source occurrences;
- new vs existing vs revival vs evolution;
- temporal change and contradictory decisions;
- distinct-function and same-name-function discrimination;
- repo/function/task retrieval at an exact commit SHA;
- multi-session, multi-hop and handoff continuation;
- attachment/transcript/timecode retrieval;
- privacy/ACL denial and source-completeness questions.

Compare four configurations:
1. Raw-history / large-context baseline.
2. Current typed-ID/metadata/FTS ledger.
3. Hybrid typed + BM25 + entity + graph + vector + temporal retrieval.
4. Configuration 3 with Type-2 adjudication only for ambiguous or high-impact cases.

Report:
- answer accuracy and source-grounded accuracy;
- Recall@K / Precision@K / MRR or nDCG where ranking applies;
- exact source/message/function ID accuracy;
- false-merge and false-split rates;
- stale/conflicting fact rate;
- p50/p95 retrieval latency;
- input/output tokens per query and context tokens returned;
- retrieval cost and extraction cost;
- ingest throughput, restart/resume correctness and dedup savings;
- downstream task acceptance / correction rate.

The proposed target is not simply fewer tokens. It is fewer tokens **per correct, source-grounded answer or accepted task**, while preserving recall and provenance. Any claimed efficiency gain must be measured on the same fixed evaluation set and model/runtime versions.

### External references

- Mem0 token-efficient memory algorithm: https://mem0.ai/blog/mem0-the-token-efficient-memory-algorithm
- Mem0 open-source implementation / benchmark notes: https://github.com/mem0ai/mem0
- Zep agent-memory benchmarks: https://www.getzep.com/research/memory-benchmarks/
- Graphiti temporal graph framework: https://github.com/getzep/graphiti
- Anthropic context engineering cookbook: https://platform.claude.com/cookbook/tool-use-context-engineering-context-engineering-tools
