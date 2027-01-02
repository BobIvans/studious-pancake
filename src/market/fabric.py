"""Read-only, provenance-bound Market Fabric export over canonical owners.

This module adds no provider transport, registry, quote engine, journal, graph,
scheduler, signer or sender. It serializes existing discovery and watermarked
observation records into immutable, verifiable envelopes.
"""
from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
import hashlib
import json
from typing import Any, Mapping

from .discovery import DiscoveryBatch
from .observations import MarketObservationV2, ObservationBatch
from .source_catalog import MarketSourceCatalog

SCHEMA_VERSION = "krypton.market-fabric.evidence.v1"
_HASH_LENGTH = 64
_COMMIT_LENGTH = 40
_FORBIDDEN_DISCOVERY_KEYS = frozenset(
    {
        "amount_out",
        "edge",
        "executable_edge",
        "expected_output",
        "guaranteed_output",
        "price",
        "quote",
        "quote_id",
    }
)


class MarketFabricError(ValueError):
    """Raised when an export cannot preserve its source evidence contract."""


def _canonical_json(value: object) -> str:
    try:
        return json.dumps(
            value,
            sort_keys=True,
            separators=(",", ":"),
            ensure_ascii=False,
            allow_nan=False,
        )
    except (TypeError, ValueError) as exc:
        raise MarketFabricError("payload is not canonical JSON data") from exc


def _sha256(value: object) -> str:
    return hashlib.sha256(_canonical_json(value).encode("utf-8")).hexdigest()


def _checked_epoch(value: str) -> float:
    try:
        parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError as exc:
        raise MarketFabricError("checked_at must be an ISO-8601 timestamp") from exc
    if parsed.tzinfo is None or parsed.utcoffset() is None:
        raise MarketFabricError("checked_at must include a timezone")
    return parsed.timestamp()


def _contains_forbidden_discovery_key(value: object) -> bool:
    if isinstance(value, Mapping):
        for key, child in value.items():
            if str(key).lower() in _FORBIDDEN_DISCOVERY_KEYS:
                return True
            if _contains_forbidden_discovery_key(child):
                return True
    elif isinstance(value, (tuple, list)):
        return any(_contains_forbidden_discovery_key(child) for child in value)
    return False


def _unsigned_envelope(
    *,
    schema_version: str,
    producer_commit_sha: str,
    canonical_ref: str,
    source_id: str,
    checked_at: str,
    evidence_kind: str,
    payload: Mapping[str, Any],
) -> dict[str, Any]:
    return {
        "schema_version": schema_version,
        "producer_commit_sha": producer_commit_sha,
        "canonical_ref": canonical_ref,
        "source_id": source_id,
        "checked_at": checked_at,
        "evidence_kind": evidence_kind,
        "payload": dict(payload),
    }


@dataclass(frozen=True, slots=True)
class MarketFabricEnvelope:
    """Immutable envelope whose hash binds schema, producer, source and payload."""

    schema_version: str
    producer_commit_sha: str
    canonical_ref: str
    source_id: str
    checked_at: str
    evidence_kind: str
    payload: Mapping[str, Any]
    payload_hash: str

    def __post_init__(self) -> None:
        if self.schema_version != SCHEMA_VERSION:
            raise MarketFabricError("unsupported Market Fabric schema")
        if (
            len(self.producer_commit_sha) != _COMMIT_LENGTH
            or any(c not in "0123456789abcdef" for c in self.producer_commit_sha.lower())
        ):
            raise MarketFabricError("producer_commit_sha must be a 40-character git SHA")
        if (
            not self.canonical_ref
            or len(self.canonical_ref) > 512
            or any(ch.isspace() for ch in self.canonical_ref)
        ):
            raise MarketFabricError("canonical_ref must be a non-empty stable reference")
        if not self.source_id or len(self.source_id) > 128:
            raise MarketFabricError("source_id is required")
        _checked_epoch(self.checked_at)
        if self.evidence_kind not in {"discovery", "observation"}:
            raise MarketFabricError("unsupported evidence kind")
        if not isinstance(self.payload, Mapping):
            raise MarketFabricError("payload must be a mapping")
        if self.evidence_kind == "discovery" and _contains_forbidden_discovery_key(
            self.payload
        ):
            raise MarketFabricError(
                "discovery metadata cannot contain quote, price or executable edge fields"
            )
        if (
            len(self.payload_hash) != _HASH_LENGTH
            or any(c not in "0123456789abcdef" for c in self.payload_hash.lower())
        ):
            raise MarketFabricError("payload_hash must be a SHA-256 digest")
        expected = _sha256(
            _unsigned_envelope(
                schema_version=self.schema_version,
                producer_commit_sha=self.producer_commit_sha,
                canonical_ref=self.canonical_ref,
                source_id=self.source_id,
                checked_at=self.checked_at,
                evidence_kind=self.evidence_kind,
                payload=self.payload,
            )
        )
        if expected != self.payload_hash:
            raise MarketFabricError("Market Fabric payload hash mismatch")

    @classmethod
    def build(
        cls,
        *,
        producer_commit_sha: str,
        canonical_ref: str,
        source_id: str,
        checked_at: str,
        evidence_kind: str,
        payload: Mapping[str, Any],
    ) -> "MarketFabricEnvelope":
        unsigned = _unsigned_envelope(
            schema_version=SCHEMA_VERSION,
            producer_commit_sha=producer_commit_sha,
            canonical_ref=canonical_ref,
            source_id=source_id,
            checked_at=checked_at,
            evidence_kind=evidence_kind,
            payload=payload,
        )
        return cls(**unsigned, payload_hash=_sha256(unsigned))

    def verify(
        self,
        *,
        expected_producer_commit_sha: str,
        expected_schema_version: str = SCHEMA_VERSION,
    ) -> bool:
        if self.schema_version != expected_schema_version:
            raise MarketFabricError("consumer schema version mismatch")
        if self.producer_commit_sha != expected_producer_commit_sha:
            raise MarketFabricError("producer commit SHA mismatch")
        expected = _sha256(
            _unsigned_envelope(
                schema_version=self.schema_version,
                producer_commit_sha=self.producer_commit_sha,
                canonical_ref=self.canonical_ref,
                source_id=self.source_id,
                checked_at=self.checked_at,
                evidence_kind=self.evidence_kind,
                payload=self.payload,
            )
        )
        if expected != self.payload_hash:
            raise MarketFabricError("Market Fabric payload hash mismatch")
        return True

    def to_dict(self) -> dict[str, Any]:
        return {
            **_unsigned_envelope(
                schema_version=self.schema_version,
                producer_commit_sha=self.producer_commit_sha,
                canonical_ref=self.canonical_ref,
                source_id=self.source_id,
                checked_at=self.checked_at,
                evidence_kind=self.evidence_kind,
                payload=self.payload,
            ),
            "payload_hash": self.payload_hash,
        }

    @classmethod
    def from_dict(cls, value: Mapping[str, Any]) -> "MarketFabricEnvelope":
        required = {
            "schema_version",
            "producer_commit_sha",
            "canonical_ref",
            "source_id",
            "checked_at",
            "evidence_kind",
            "payload",
            "payload_hash",
        }
        if set(value) != required:
            raise MarketFabricError("envelope fields do not match the closed schema")
        return cls(**dict(value))


def _source(catalog: MarketSourceCatalog, source_id: str) -> None:
    try:
        catalog.require(source_id)
    except ValueError as exc:
        raise MarketFabricError(f"unregistered market source: {source_id}") from exc


def export_discovery_batch(
    batch: DiscoveryBatch,
    *,
    catalog: MarketSourceCatalog,
    producer_commit_sha: str,
    checked_at: str,
) -> tuple[MarketFabricEnvelope, ...]:
    """Export discovery metadata only; one independently hash-bound envelope per pool."""
    receipts = {receipt.identity: receipt for receipt in batch.receipts}
    envelopes: list[MarketFabricEnvelope] = []
    for market in batch.markets:
        _source(catalog, market.source_id)
        receipt = receipts.get(market.receipt_id)
        if receipt is None or receipt.source_id != market.source_id:
            raise MarketFabricError("discovery market is not bound to its source receipt")
        payload = {
            "kind": "pool_discovery",
            "market": {
                "domain": market.domain,
                "market_id": market.market_id,
                "mints": list(market.mints),
                "venue_label": market.venue_label,
                "identity": market.identity,
            },
            "receipt": {
                "identity": receipt.identity,
                "request_fingerprint": receipt.request_fingerprint,
                "response_hash": receipt.response_hash,
                "observed_at": receipt.observed_at,
                "http_status": receipt.http_status,
                "error": receipt.error,
            },
            "batch": {
                "market_count": batch.market_count,
                "rejections": [list(item) for item in batch.rejections],
                "truncated": batch.truncated,
            },
        }
        envelopes.append(
            MarketFabricEnvelope.build(
                producer_commit_sha=producer_commit_sha,
                canonical_ref=f"{market.domain}:pool:{market.market_id}",
                source_id=market.source_id,
                checked_at=checked_at,
                evidence_kind="discovery",
                payload=payload,
            )
        )
    return tuple(envelopes)


def _observation_payload(
    observation: MarketObservationV2,
    batch: ObservationBatch,
    *,
    checked_epoch: float,
) -> dict[str, Any]:
    cursor = observation.cursor
    generation = observation.generation
    watermark = batch.watermark
    return {
        "kind": "market_observation_v2",
        "observation": {
            "observation_id": observation.observation_id,
            "provider": observation.provider,
            "source": observation.source,
            "input_mint": observation.input_mint,
            "output_mint": observation.output_mint,
            "input_amount": observation.input_amount,
            "expected_output": observation.expected_output,
            "guaranteed_output": observation.guaranteed_output,
            "slot": observation.slot,
            "observed_at": observation.observed_at,
            "provider_timestamp": observation.provider_timestamp,
            "root_slot": observation.root_slot,
            "quote_id": observation.quote_id,
            "confidence": observation.confidence,
            "commitment": observation.commitment,
            "expires_at": observation.expires_at,
            "stale_at_export": (
                observation.expires_at is not None
                and checked_epoch >= observation.expires_at
            ),
            "request_fingerprint": observation.request_fingerprint,
            "response_hash": observation.response_hash,
            "correlation_labels": list(observation.correlation_labels),
            "generation": {
                "genesis_hash": generation.genesis_hash,
                "provider_generation": generation.provider_generation,
                "asset_generation": generation.asset_generation,
                "policy_generation": generation.policy_generation,
                "code_generation": generation.code_generation,
                "identity": generation.identity,
            },
            "cursor": (
                {
                    "source": cursor.source,
                    "partition": cursor.partition,
                    "offset": cursor.offset,
                    "slot": cursor.slot,
                    "reconnect_epoch": cursor.reconnect_epoch,
                    "key": cursor.key,
                }
                if cursor is not None
                else None
            ),
            "correction_kind": observation.correction_kind.value,
            "supersedes_id": observation.supersedes_id,
        },
        "batch": {
            "batch_id": batch.batch_id,
            "generation_identity": batch.generation_identity,
            "published_at": batch.published_at,
            "completeness": batch.completeness.value,
            "degraded_reasons": list(batch.degraded_reasons),
            "policy": {
                "policy_id": batch.policy.policy_id,
                "required_sources": list(batch.policy.required_sources),
                "max_slot_skew": batch.policy.max_slot_skew,
                "minimum_observations": batch.policy.minimum_observations,
            },
            "watermark": {
                "identity": watermark.identity,
                "minimum_slot": watermark.minimum_slot,
                "maximum_slot": watermark.maximum_slot,
                "reconnect_epoch": watermark.reconnect_epoch,
                "cursors": [
                    {
                        "source": item.source,
                        "partition": item.partition,
                        "offset": item.offset,
                        "slot": item.slot,
                        "reconnect_epoch": item.reconnect_epoch,
                    }
                    for item in watermark.cursors
                ],
            },
            "observation_count": len(batch.observations),
        },
    }


def export_observation_batch(
    batch: ObservationBatch,
    *,
    bindings: Mapping[str, tuple[str, str]],
    catalog: MarketSourceCatalog,
    producer_commit_sha: str,
    checked_at: str,
) -> tuple[MarketFabricEnvelope, ...]:
    """Export original, corrected and retracted records with their batch watermark.

    Bindings map each observation identity to (canonical_ref, source_id).
    Explicit bindings prevent an inferred pair string being mistaken for a
    canonical pool or market identity.
    """
    identities = [item.observation_id for item in batch.observations]
    if len(identities) != len(set(identities)):
        raise MarketFabricError("duplicate observation identities in batch")
    if set(bindings) != set(identities):
        raise MarketFabricError("every observation requires exactly one canonical binding")
    checked_epoch = _checked_epoch(checked_at)
    envelopes: list[MarketFabricEnvelope] = []
    for observation in batch.observations:
        canonical_ref, source_id = bindings[observation.observation_id]
        _source(catalog, source_id)
        if source_id not in {observation.source, observation.provider}:
            raise MarketFabricError("canonical binding source differs from observation provenance")
        envelopes.append(
            MarketFabricEnvelope.build(
                producer_commit_sha=producer_commit_sha,
                canonical_ref=canonical_ref,
                source_id=source_id,
                checked_at=checked_at,
                evidence_kind="observation",
                payload=_observation_payload(
                    observation, batch, checked_epoch=checked_epoch
                ),
            )
        )
    return tuple(envelopes)
