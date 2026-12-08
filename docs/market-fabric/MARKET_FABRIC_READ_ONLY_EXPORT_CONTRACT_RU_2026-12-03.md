# Krypton Market Fabric — Read-only Web3 Export Contract

**Статус:** PROPOSED / documentation-only / Draft PR.  
**Дата:** 2026-12-03.  
**Владелец:** Studious Pancake — canonical Web3 source, market identity, observation and graph evidence.  
**Consumer:** Miniature Inference — Krypton Market-of-Markets projection and Laya tasks.

## 1. Purpose

Define the read-only producer boundary for Krypton's federated Market-of-Markets. Studious Pancake remains the source of truth for its existing Web3 market-data structures. Miniature may consume versioned evidence for display, search and planning, but must not copy or replace Studious's source catalog, asset identity, observation store, market graph, quote logic, provider governance or paper/shadow runtime.

This is a contract proposal, not a new export API or a claim that the consumer integration is already implemented.

## 2. Existing canonical producers to reuse

### Market source catalog

The installed source owner is src/market/source_catalog.py:

- MarketDataSource: source_id, label, family, domains, access, evidence_urls and limitation.
- SourceAccess: public-rate-limited, free-tier-key-required, open-source-rpc-or-host-required and access-not-verified.
- SourceFamily: discovery, AMM, orderbook, router, reference, RPC, CEX, lending and infrastructure.
- MarketSourceCatalog: checked_at plus a unique, sorted source collection; listings do not authorize graph or HTTP use.

The source inventory is not an exhaustive registry of all external markets. Do not extrapolate its coverage to 100% of Web3 or claim a provider's open-source SDK makes its paid service free.

### Read-only discovery

The installed src/market/discovery.py explicitly uses a caller-supplied governed Transport. It creates no HTTP client, credentials, scheduler, subscriptions or background task.

A DiscoveredMarket is metadata with a receipt; it is not a price observation, executable edge, amount-specific quote or verified market identity. Multiple provider records for one physical pool must be deduplicated without losing their individual receipts.

### Canonical observations and watermarks

The installed src/market/observations.py owns MarketObservationV2 and its evidence metadata:

- provider, source, mints and amount fields;
- input_amount, expected_output and guaranteed_output remain distinct;
- quote_id, confidence, commitment, expiry, request fingerprint and response hash;
- provider timestamp, root slot and generation identity;
- source cursor, correction_kind and supersedes_id.

ObservationGeneration binds genesis, provider, asset, policy and code generations. ObservationWatermark binds source cursors, slot bounds and reconnect epoch. CompletenessState is COMPLETE, DEGRADED or BLOCKED.

The installed src/market/streams.py owns durable source cursors, reconnect epochs, backfill gating and atomic watermarked publication. Persisted cursors prove resume position, not source completeness.

### Shadow graph ingestion

The installed src/strategy/market_graph_ingest.py consumes only explicit ShadowMarketBinding records and canonical MarketObservationV2. Discovery/reference records cannot become graph quotes. Its graph snapshot is explicitly shadow-only. A caller-supplied decoder_revision is provenance, not decoder certification or live authorization.

Krypton must not reinterpret a discovery pool record as a quote or promote a shadow graph edge to a tradable route.

## 3. Producer/consumer separation

| Concern | Canonical producer | Market Fabric consumer |
|---|---|---|
| Web3 source metadata | Existing MarketSourceCatalog | Render source directory card with limitations |
| Pool/venue discovery | Existing bounded discovery adapter | Render discovery-only metadata |
| Asset identity | Existing Studious asset registry/identity owners | Reference by stable owner ID |
| Observation state | MarketObservationV2 and its owner | Render only with source/generation/time metadata |
| Completeness/freshness | ObservationWatermark and completeness policy | Preserve verdict and blockers verbatim |
| Market graph | Existing graph and shadow-ingest owners | Read-only graph projection |
| Quote/edge qualification | Existing amount-specific qualification owners | Never infer from discovery or source presence |
| Permissions/transport | Existing provider_governance and Transport | No separate HTTP client or credential store |
| Task orchestration | Miniature | Submit a user-approved read task; no second scheduler |

## 4. Proposed read-only export envelope

A future adapter may wrap existing owner objects in an envelope. It must not create new authoritative business facts.

~~~json
{
  "schema": "studious.market-evidence-envelope.v1",
  "producer": {
    "repository": "BobIvans/studious-pancake",
    "commit_sha": "exact-producer-sha",
    "component": "existing-market-owner",
    "schema_version": "existing-owner-schema"
  },
  "evidence_kind": "source_catalog|discovery_batch|observation_batch|shadow_graph_snapshot",
  "canonical_ref": "existing-owner-id-or-artifact-ref",
  "captured_at": "timestamp",
  "content_sha256": "hash-of-exact-export-bytes",
  "completeness": {
    "state": "complete|degraded|blocked|not_applicable",
    "watermark_ref": null,
    "reasons": []
  },
  "access": {
    "mode": "read_only",
    "permission_profile": "existing-governed-profile"
  },
  "payload_ref": "immutable-artifact-reference"
}
~~~

All placeholder values above are schema examples, not current live values.

### Required envelope semantics

- Bind every export to the exact Studious commit SHA, schema version, owner ID and payload hash.
- Preserve original provider/source identifiers and evidence URLs.
- Preserve raw response hash, request fingerprint, observation timestamps, source cursors, generation and correction history where supplied.
- Preserve completeness state and its reasons; do not convert DEGRADED/BLOCKED into a healthy listing.
- Preserve expected and guaranteed output separately.
- A discovery batch stays discovery-only.
- Shadow graph snapshots remain shadow evidence.
- Missing fields stay absent or UNKNOWN. Never synthesize zero, current price, quote, depth, capacity or profitability.

## 5. Consumer contract for Miniature

The Miniature connector may:

1. fetch an explicitly requested read-only artifact or existing MCP/tool result;
2. validate producer repository SHA, schema, hash and canonical reference;
3. index names and metadata for cross-domain directory search;
4. display source limitations, access requirements, freshness and completeness;
5. link back to exact producer evidence;
6. request a new read-only task through Miniature's existing Task DAG when user-approved.

The connector may not:

- create a duplicate Studious asset, venue, source or market registry;
- create a second quote/observation store or graph;
- construct executable edges from discovery metadata;
- create HTTP clients, subscriptions, retries or credentials outside existing governed owners;
- infer market completeness from the number of sources;
- claim data can be redistributed commercially without verified rights;
- write, borrow, sign, send, deploy or trade.

## 6. Versioning and invalidation

- Producer commit SHA and source/policy/code generation are part of the evidence identity.
- A new producer SHA does not silently rewrite an old consumer snapshot.
- Schema incompatibility yields an explicit unsupported/blocked result.
- Reorgs, corrections, retractions, cursor regressions and reconnect gaps remain visible.
- Consumers must expire or mark stale derived indexes when their producer snapshot is superseded.
- A correction supersedes the prior record; it does not erase the audit trail.
- Same-tier conflicting evidence remains unresolved and blocks dependent high-impact decisions.

## 7. Implementation order

1. Revalidate exact current main SHA and existing owner code/CI.
2. Identify one existing read-only retrieval surface that can return canonical source/observation artifacts.
3. Add a narrow typed envelope adapter without changing underlying market owners.
4. Add producer contract tests for SHA binding, schema mismatch, UNKNOWN preservation, completeness propagation and correction lineage.
5. Add Miniature consumer contract tests using immutable offline fixtures.
6. Only after independent acceptance, permit a bounded read-only Market Fabric integration task.

No new data collector, transport, quote engine, market graph, source registry, journal, scheduler or execution authority is justified by this contract.

## 8. Acceptance criteria

- Existing Studious owners remain authoritative and unchanged unless a separate owner-approved implementation PR is created.
- Every envelope includes producer SHA, schema, canonical reference, payload hash and evidence kind.
- Discovery records cannot be mistaken for observations or executable quotes.
- Watermark/completeness/correction semantics survive serialization.
- Market observations preserve expected_output and guaranteed_output independently.
- UNKNOWN, stale, degraded and blocked remain explicit.
- Consumer access is read-only and uses existing governed data surfaces.
- No live signer, sender, borrow, payment, deployment or trading capability is added.
- No claim is made that the Miniature Market Fabric or Android edge node is operational.

## 9. Related work

- Miniature PR #73 — Laya Task Language: https://github.com/BobIvans/miniature-infrence/pull/73
- Miniature Market-of-Markets / Android companion contract is proposed as a separate Miniature PR.
- Studious current source catalog: https://github.com/BobIvans/studious-pancake/blob/main/src/market/source_catalog.py
- Studious current observations: https://github.com/BobIvans/studious-pancake/blob/main/src/market/observations.py
- Studious current streams: https://github.com/BobIvans/studious-pancake/blob/main/src/market/streams.py
- Studious current bounded discovery: https://github.com/BobIvans/studious-pancake/blob/main/src/market/discovery.py
- Studious current graph ingest: https://github.com/BobIvans/studious-pancake/blob/main/src/strategy/market_graph_ingest.py

## 10. Non-goals

This PR does not implement a public data export endpoint, cross-domain marketplace, global market completeness claim, new source catalog, live market subscription, execution/quote integration, Android app, residential IP proxy, payment, signing, borrowing or auto-trading.

It is documentation-only, Draft and unmerged. No runtime tests or CI pass are claimed.
