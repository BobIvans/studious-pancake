from __future__ import annotations

from dataclasses import replace

import pytest

from src.market.discovery import DiscoveredMarket, DiscoveryBatch, DiscoveryReceipt
from src.market.fabric import (
    MarketFabricEnvelope,
    MarketFabricError,
    export_discovery_batch,
    export_observation_batch,
)
from src.market.observations import (
    CompletenessPolicy,
    CompletenessState,
    CorrectionKind,
    MarketObservationV2,
    ObservationBatch,
    ObservationGeneration,
    ObservationWatermark,
    SourceCursor,
)
from src.market.source_catalog import (
    MarketDataSource,
    MarketSourceCatalog,
    SourceAccess,
    SourceFamily,
)

PRODUCER_SHA = "a" * 40
CHECKED_AT = "2027-01-02T01:00:00+02:00"
MINT_A = "So11111111111111111111111111111111111111112"
MINT_B = "EPjFWdd5AufqSSqeM2q1xZYbapC8G4wEGGkZwyTDt1v"


def catalog() -> MarketSourceCatalog:
    return MarketSourceCatalog(
        checked_at="2027-01-02",
        sources=(
            MarketDataSource(
                source_id="raydium",
                label="Raydium",
                family=SourceFamily.AMM,
                domains=("solana-mainnet",),
                access=SourceAccess.PUBLIC_LIMITED,
                evidence_urls=("https://docs.raydium.io/",),
                limitation="Public discovery and read-only state only.",
            ),
        ),
    )


def observation(
    *,
    correction_kind: CorrectionKind = CorrectionKind.ORIGINAL,
    supersedes_id: str | None = None,
    expires_at: float | None = None,
) -> MarketObservationV2:
    cursor = SourceCursor("raydium", "pool-1", 12, 100, 2)
    return MarketObservationV2(
        provider="raydium",
        source="raydium",
        input_mint=MINT_A,
        output_mint=MINT_B,
        input_amount=100,
        expected_output=125,
        guaranteed_output=120,
        slot=100,
        observed_at=1_798_840_000.0,
        confidence="UNKNOWN",
        commitment="finalized",
        expires_at=expires_at,
        response_hash="UNKNOWN",
        generation=ObservationGeneration(
            genesis_hash="genesis",
            provider_generation="provider-v2",
            asset_generation="asset-v4",
            policy_generation="policy-v1",
            code_generation=PRODUCER_SHA,
        ),
        cursor=cursor,
        correction_kind=correction_kind,
        supersedes_id=supersedes_id,
    )


def batch(items: tuple[MarketObservationV2, ...]) -> ObservationBatch:
    cursor = SourceCursor("raydium", "pool-1", 12, 100, 2)
    watermark = ObservationWatermark((cursor,), 100, 100, 2)
    retracted = any(
        item.correction_kind is CorrectionKind.RETRACTION for item in items
    )
    return ObservationBatch(
        items,
        watermark=watermark,
        policy=CompletenessPolicy(
            "fabric-test",
            ("raydium",),
            max_slot_skew=0,
            minimum_observations=1,
        ),
        completeness=(
            CompletenessState.DEGRADED if retracted else CompletenessState.COMPLETE
        ),
        degraded_reasons=("contains_retraction",) if retracted else (),
        published_at=1_798_844_001.0,
    )


def test_discovery_export_is_metadata_not_quote_or_executable_edge() -> None:
    receipt = DiscoveryReceipt(
        source_id="raydium",
        request_fingerprint="b" * 64,
        response_hash="c" * 64,
        observed_at=1_800_000_000.0,
        http_status=200,
    )
    market = DiscoveredMarket(
        domain="solana-mainnet",
        market_id="11111111111111111111111111111111",
        mints=(MINT_A, MINT_B),
        venue_label="raydium",
        source_id="raydium",
        receipt_id=receipt.identity,
    )
    envelopes = export_discovery_batch(
        DiscoveryBatch((market,), (receipt,), (), False),
        catalog=catalog(),
        producer_commit_sha=PRODUCER_SHA,
        checked_at=CHECKED_AT,
    )
    assert len(envelopes) == 1
    envelope = envelopes[0]
    assert envelope.evidence_kind == "discovery"
    assert envelope.canonical_ref.endswith(market.market_id)
    assert "expected_output" not in str(envelope.payload)
    assert "guaranteed_output" not in str(envelope.payload)
    assert "quote" not in str(envelope.payload).lower()
    assert envelope.verify(expected_producer_commit_sha=PRODUCER_SHA)


def test_observation_export_preserves_expected_guaranteed_outputs_and_unknown() -> None:
    item = observation(expires_at=1_798_844_002.0)
    result = export_observation_batch(
        batch((item,)),
        bindings={item.observation_id: ("solana-mainnet:pool:pool-1", "raydium")},
        catalog=catalog(),
        producer_commit_sha=PRODUCER_SHA,
        checked_at=CHECKED_AT,
    )[0]
    payload = result.payload["observation"]
    assert payload["expected_output"] == 125
    assert payload["guaranteed_output"] == 120
    assert payload["confidence"] == "UNKNOWN"
    assert payload["response_hash"] == "UNKNOWN"
    assert payload["expires_at"] == 1_798_844_002.0
    assert payload["stale_at_export"] is True


def test_watermark_completeness_generation_and_cursor_are_preserved() -> None:
    item = observation()
    result = export_observation_batch(
        batch((item,)),
        bindings={item.observation_id: ("solana-mainnet:pool:pool-1", "raydium")},
        catalog=catalog(),
        producer_commit_sha=PRODUCER_SHA,
        checked_at=CHECKED_AT,
    )[0]
    payload = result.payload["batch"]
    assert payload["completeness"] == "complete"
    assert payload["watermark"]["minimum_slot"] == 100
    assert payload["watermark"]["maximum_slot"] == 100
    assert payload["watermark"]["cursors"][0]["reconnect_epoch"] == 2
    assert result.payload["observation"]["generation"]["identity"] == item.generation.identity
    assert result.payload["observation"]["cursor"]["offset"] == 12


def test_correction_and_retraction_lineage_is_not_collapsed() -> None:
    original = observation()
    retraction = observation(
        correction_kind=CorrectionKind.RETRACTION,
        supersedes_id=original.observation_id,
    )
    items = (original, retraction)
    bindings = {
        item.observation_id: ("solana-mainnet:pool:pool-1", "raydium")
        for item in items
    }
    exported = export_observation_batch(
        batch(items),
        bindings=bindings,
        catalog=catalog(),
        producer_commit_sha=PRODUCER_SHA,
        checked_at=CHECKED_AT,
    )
    by_id = {item.payload["observation"]["observation_id"]: item for item in exported}
    corrected_payload = by_id[retraction.observation_id].payload["observation"]
    assert corrected_payload["correction_kind"] == "retraction"
    assert corrected_payload["supersedes_id"] == original.observation_id
    assert len(exported) == 2


def test_missing_or_unregistered_binding_fails_closed() -> None:
    item = observation()
    with pytest.raises(MarketFabricError, match="exactly one canonical binding"):
        export_observation_batch(
            batch((item,)),
            bindings={},
            catalog=catalog(),
            producer_commit_sha=PRODUCER_SHA,
            checked_at=CHECKED_AT,
        )
    with pytest.raises(MarketFabricError, match="unregistered market source"):
        export_observation_batch(
            batch((item,)),
            bindings={item.observation_id: ("solana-mainnet:pool:pool-1", "unknown")},
            catalog=catalog(),
            producer_commit_sha=PRODUCER_SHA,
            checked_at=CHECKED_AT,
        )


def test_duplicate_observation_identities_are_rejected() -> None:
    item = observation()
    with pytest.raises(MarketFabricError, match="duplicate observation identities"):
        export_observation_batch(
            batch((item, item)),
            bindings={item.observation_id: ("solana-mainnet:pool:pool-1", "raydium")},
            catalog=catalog(),
            producer_commit_sha=PRODUCER_SHA,
            checked_at=CHECKED_AT,
        )


def test_envelope_hash_commit_and_schema_mismatch_are_rejected() -> None:
    item = observation()
    envelope = export_observation_batch(
        batch((item,)),
        bindings={item.observation_id: ("solana-mainnet:pool:pool-1", "raydium")},
        catalog=catalog(),
        producer_commit_sha=PRODUCER_SHA,
        checked_at=CHECKED_AT,
    )[0]
    with pytest.raises(MarketFabricError, match="commit SHA mismatch"):
        envelope.verify(expected_producer_commit_sha="b" * 40)
    with pytest.raises(MarketFabricError, match="schema version mismatch"):
        envelope.verify(
            expected_producer_commit_sha=PRODUCER_SHA,
            expected_schema_version="krypton.market-fabric.other.v1",
        )
    with pytest.raises(MarketFabricError, match="payload hash mismatch"):
        replace(envelope, payload={**envelope.payload, "tampered": True})


def test_round_trip_requires_exact_closed_envelope_schema() -> None:
    item = observation()
    envelope = export_observation_batch(
        batch((item,)),
        bindings={item.observation_id: ("solana-mainnet:pool:pool-1", "raydium")},
        catalog=catalog(),
        producer_commit_sha=PRODUCER_SHA,
        checked_at=CHECKED_AT,
    )[0]
    restored = MarketFabricEnvelope.from_dict(envelope.to_dict())
    assert restored == envelope
    tampered = envelope.to_dict()
    tampered["unreviewed_permission"] = "send"
    with pytest.raises(MarketFabricError, match="closed schema"):
        MarketFabricEnvelope.from_dict(tampered)
