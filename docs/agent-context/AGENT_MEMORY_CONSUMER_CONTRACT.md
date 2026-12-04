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
