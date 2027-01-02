"""Typed, offline research workflow contract for the existing flashloan owners.

This module describes and evaluates evidence receipts. It is not a scheduler,
worker runtime, market database, capital ledger, quote engine, or executor.
Miniature owns Task DAGs and leases; Studious owns the domain evidence.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass
from enum import StrEnum
import hashlib
import json
import re
from typing import Any, Mapping, Sequence

SCHEMA_VERSION = "studious.flashloan-research-task.v1"
RESULT_SCHEMA_VERSION = "studious.flashloan-research-result.v1"
REPOSITORY = "BobIvans/studious-pancake"
_SHA40 = re.compile(r"^[0-9a-f]{40}$")
_SHA64 = re.compile(r"^[0-9a-f]{64}$")
_IDENTIFIER = re.compile(r"^[A-Za-z0-9][A-Za-z0-9_.:-]{0,127}$")

STAGE_ORDER = (
    "source_dossier",
    "identity_state",
    "capital_evidence",
    "builder_conformance",
    "exact_simulation",
    "paper_replay",
    "independent_evaluation",
    "repo_intel_export",
)

STAGE_CAPABILITIES: Mapping[str, frozenset[str]] = {
    "source_dossier": frozenset({"market_read", "repo_intel_read"}),
    "identity_state": frozenset({"asset_identity_read", "market_read"}),
    "capital_evidence": frozenset({"capital_read"}),
    "builder_conformance": frozenset({"unsigned_builder_audit"}),
    "exact_simulation": frozenset({"simulation"}),
    "paper_replay": frozenset({"paper_shadow"}),
    "independent_evaluation": frozenset({"independent_review"}),
    "repo_intel_export": frozenset({"repo_intel_export"}),
}
ALLOWED_CAPABILITIES = frozenset(
    capability for values in STAGE_CAPABILITIES.values() for capability in values
)


class ResearchWorkflowError(ValueError):
    """Raised when a research workflow packet or evidence set is invalid."""


class StageOutcome(StrEnum):
    ACCEPTED = "ACCEPTED"
    REJECTED = "REJECTED"
    BLOCKED = "BLOCKED"
    UNKNOWN = "UNKNOWN"
    NO_TRADE = "NO_TRADE"


class WorkflowStatus(StrEnum):
    ACCEPTED = "ACCEPTED"
    REJECTED = "REJECTED"
    BLOCKED = "BLOCKED"
    NO_TRADE = "NO_TRADE"


def _require_text(value: object, field: str, *, max_length: int = 256) -> str:
    if (
        not isinstance(value, str)
        or not value.strip()
        or len(value) > max_length
        or value != value.strip()
    ):
        raise ResearchWorkflowError(f"{field}_INVALID")
    return value


def _require_int(value: object, field: str, *, minimum: int = 0) -> int:
    if isinstance(value, bool) or not isinstance(value, int) or value < minimum:
        raise ResearchWorkflowError(f"{field}_INVALID")
    return value


def _require_digest(value: object, field: str, *, length: int) -> str:
    if not isinstance(value, str) or re.fullmatch(
        r"[0-9a-f]{" + str(length) + r"}", value
    ) is None:
        raise ResearchWorkflowError(f"{field}_INVALID")
    return value


def _unique(values: Sequence[str], field: str) -> tuple[str, ...]:
    if isinstance(values, (str, bytes, bytearray)):
        raise ResearchWorkflowError(f"{field}_INVALID")
    try:
        result = tuple(values)
    except TypeError as exc:
        raise ResearchWorkflowError(f"{field}_INVALID") from exc
    if any(not isinstance(value, str) or not value for value in result):
        raise ResearchWorkflowError(f"{field}_INVALID")
    if len(result) != len(set(result)):
        raise ResearchWorkflowError(f"{field}_DUPLICATE")
    return result


def _canonical(value: object) -> bytes:
    try:
        return json.dumps(
            value,
            ensure_ascii=False,
            sort_keys=True,
            separators=(",", ":"),
            allow_nan=False,
        ).encode("utf-8")
    except (TypeError, ValueError) as exc:
        raise ResearchWorkflowError("CANONICAL_JSON_INVALID") from exc


def _hash(value: object) -> str:
    return hashlib.sha256(_canonical(value)).hexdigest()


@dataclass(frozen=True, slots=True)
class ResearchTaskBudget:
    """Hard task budget. External paid spend is prohibited in this contract."""

    wall_clock_seconds: int
    compute_units: int
    external_calls: int
    external_spend_micros: int = 0

    def __post_init__(self) -> None:
        _require_int(self.wall_clock_seconds, "WALL_CLOCK_SECONDS", minimum=1)
        _require_int(self.compute_units, "COMPUTE_UNITS", minimum=1)
        _require_int(self.external_calls, "EXTERNAL_CALLS")
        _require_int(self.external_spend_micros, "EXTERNAL_SPEND_MICROS")
        if self.external_spend_micros != 0:
            raise ResearchWorkflowError("PAID_EXTERNAL_SPEND_FORBIDDEN")


@dataclass(frozen=True, slots=True)
class ResearchTaskPacket:
    """Versioned cross-repository task intent; it cannot grant execution authority."""

    task_id: str
    idempotency_key: str
    objective: str
    repository: str
    source_commit_sha: str
    control_plane_repository: str
    control_plane_commit_sha: str
    created_at: int
    deadline_at: int
    maximum_evidence_age_seconds: int
    source_allowlist: tuple[str, ...]
    capability_allowlist: tuple[str, ...]
    budget: ResearchTaskBudget
    schema_version: str = SCHEMA_VERSION

    def __post_init__(self) -> None:
        if self.schema_version != SCHEMA_VERSION:
            raise ResearchWorkflowError("TASK_SCHEMA_UNSUPPORTED")
        for field in ("task_id", "idempotency_key", "objective"):
            _require_text(getattr(self, field), field.upper())
        if not _IDENTIFIER.fullmatch(self.task_id):
            raise ResearchWorkflowError("TASK_ID_INVALID")
        _require_digest(self.idempotency_key, "IDEMPOTENCY_KEY", length=64)
        if self.repository != REPOSITORY:
            raise ResearchWorkflowError("SOURCE_REPOSITORY_NOT_ADMITTED")
        _require_digest(self.source_commit_sha, "SOURCE_COMMIT_SHA", length=40)
        _require_text(self.control_plane_repository, "CONTROL_PLANE_REPOSITORY")
        _require_digest(self.control_plane_commit_sha, "CONTROL_PLANE_COMMIT_SHA", length=40)
        created = _require_int(self.created_at, "TASK_CREATED_AT")
        deadline = _require_int(self.deadline_at, "TASK_DEADLINE_AT", minimum=1)
        if deadline <= created or deadline - created > self.budget.wall_clock_seconds:
            raise ResearchWorkflowError("TASK_DEADLINE_OUTSIDE_BUDGET")
        _require_int(
            self.maximum_evidence_age_seconds,
            "MAXIMUM_EVIDENCE_AGE_SECONDS",
            minimum=1,
        )
        sources = _unique(self.source_allowlist, "SOURCE_ALLOWLIST")
        if not sources or any(not _IDENTIFIER.fullmatch(source) for source in sources):
            raise ResearchWorkflowError("SOURCE_ALLOWLIST_INVALID")
        object.__setattr__(self, "source_allowlist", sources)
        capabilities = _unique(self.capability_allowlist, "CAPABILITY_ALLOWLIST")
        object.__setattr__(self, "capability_allowlist", capabilities)
        if not capabilities or not set(capabilities).issubset(ALLOWED_CAPABILITIES):
            raise ResearchWorkflowError("CAPABILITY_ALLOWLIST_INVALID")
        missing = {
            capability
            for stage in STAGE_ORDER
            for capability in STAGE_CAPABILITIES[stage]
        } - set(capabilities)
        if missing:
            raise ResearchWorkflowError(
                "CAPABILITY_ALLOWLIST_INCOMPLETE:" + ",".join(sorted(missing))
            )

    def to_dict(self) -> dict[str, Any]:
        return {
            "schema_version": self.schema_version,
            "task_id": self.task_id,
            "idempotency_key": self.idempotency_key,
            "objective": self.objective,
            "repository": self.repository,
            "source_commit_sha": self.source_commit_sha,
            "control_plane_repository": self.control_plane_repository,
            "control_plane_commit_sha": self.control_plane_commit_sha,
            "created_at": self.created_at,
            "deadline_at": self.deadline_at,
            "maximum_evidence_age_seconds": self.maximum_evidence_age_seconds,
            "source_allowlist": list(self.source_allowlist),
            "capability_allowlist": list(self.capability_allowlist),
            "budget": asdict(self.budget),
            "execution_authority": "NONE",
            "live_enabled": False,
            "sign_enabled": False,
            "send_enabled": False,
        }


@dataclass(frozen=True, slots=True)
class ResearchStageReceipt:
    """Small immutable receipt. Payloads live in the canonical evidence owners."""

    stage: str
    outcome: StageOutcome
    producer_commit_sha: str
    recorded_at: int
    source_ids: tuple[str, ...]
    artifact_hashes: tuple[str, ...]
    compute_units: int
    external_calls: int
    external_spend_micros: int = 0
    expires_at: int | None = None
    blocker_codes: tuple[str, ...] = ()
    reviewer_id: str | None = None
    reviewer_commit_sha: str | None = None
    independent_review: bool = False

    def __post_init__(self) -> None:
        if self.stage not in STAGE_ORDER:
            raise ResearchWorkflowError("STAGE_UNKNOWN")
        try:
            outcome = StageOutcome(self.outcome)
        except ValueError as exc:
            raise ResearchWorkflowError("STAGE_OUTCOME_INVALID") from exc
        object.__setattr__(self, "outcome", outcome)
        _require_digest(self.producer_commit_sha, "PRODUCER_COMMIT_SHA", length=40)
        _require_int(self.recorded_at, "RECEIPT_RECORDED_AT")
        _require_int(self.compute_units, "RECEIPT_COMPUTE_UNITS")
        _require_int(self.external_calls, "RECEIPT_EXTERNAL_CALLS")
        _require_int(self.external_spend_micros, "RECEIPT_EXTERNAL_SPEND")
        if self.external_spend_micros != 0:
            raise ResearchWorkflowError("PAID_EXTERNAL_SPEND_FORBIDDEN")
        if self.expires_at is not None:
            _require_int(self.expires_at, "RECEIPT_EXPIRES_AT", minimum=1)
            if self.expires_at <= self.recorded_at:
                raise ResearchWorkflowError("RECEIPT_EXPIRY_INVALID")
        sources = _unique(self.source_ids, "RECEIPT_SOURCE_IDS")
        if any(not _IDENTIFIER.fullmatch(item) for item in sources):
            raise ResearchWorkflowError("RECEIPT_SOURCE_IDS_INVALID")
        object.__setattr__(self, "source_ids", sources)
        artifacts = _unique(self.artifact_hashes, "RECEIPT_ARTIFACT_HASHES")
        object.__setattr__(self, "artifact_hashes", artifacts)
        for artifact in artifacts:
            _require_digest(artifact, "ARTIFACT_HASH", length=64)
        object.__setattr__(
            self,
            "blocker_codes",
            _unique(self.blocker_codes, "RECEIPT_BLOCKER_CODES"),
        )
        if outcome is StageOutcome.ACCEPTED and not artifacts:
            raise ResearchWorkflowError("ACCEPTED_STAGE_REQUIRES_ARTIFACT")
        if outcome in {StageOutcome.BLOCKED, StageOutcome.REJECTED} and not self.blocker_codes:
            raise ResearchWorkflowError("BLOCKED_OR_REJECTED_STAGE_REQUIRES_REASON")
        if self.stage == "independent_evaluation":
            if (
                not self.independent_review
                or self.reviewer_id is None
                or self.reviewer_commit_sha is None
            ):
                raise ResearchWorkflowError("INDEPENDENT_EVALUATOR_REQUIRED")
            _require_text(self.reviewer_id, "REVIEWER_ID")
            _require_digest(self.reviewer_commit_sha, "REVIEWER_COMMIT_SHA", length=40)
        elif self.independent_review or self.reviewer_id is not None or self.reviewer_commit_sha is not None:
            raise ResearchWorkflowError("REVIEWER_FIELDS_ONLY_ALLOWED_ON_EVALUATOR_STAGE")


@dataclass(frozen=True, slots=True)
class WorkflowDecision:
    schema_version: str
    task_id: str
    status: WorkflowStatus
    accepted_stages: tuple[str, ...]
    blocked_stages: tuple[str, ...]
    blocker_codes: tuple[str, ...]
    total_compute_units: int
    total_external_calls: int
    external_spend_micros: int
    execution_authority: str
    live_enabled: bool
    sign_enabled: bool
    send_enabled: bool
    workflow_hash: str

    def to_dict(self) -> dict[str, Any]:
        value = asdict(self)
        value["status"] = self.status.value
        return value


def evaluate_research_workflow(
    task: ResearchTaskPacket,
    receipts: Sequence[ResearchStageReceipt],
    *,
    now: int,
) -> WorkflowDecision:
    """Evaluate existing stage receipts without running workers or mutating state."""
    if not isinstance(task, ResearchTaskPacket):
        raise ResearchWorkflowError("TASK_PACKET_INVALID")
    if isinstance(receipts, (str, bytes, bytearray)) or not isinstance(receipts, Sequence):
        raise ResearchWorkflowError("RECEIPT_SEQUENCE_INVALID")
    if any(not isinstance(item, ResearchStageReceipt) for item in receipts):
        raise ResearchWorkflowError("RECEIPT_ITEM_INVALID")
    now = _require_int(now, "EVALUATION_TIME")
    blockers: list[str] = []
    accepted: list[str] = []
    blocked: list[str] = []
    by_stage: dict[str, ResearchStageReceipt] = {}

    task_window_valid = task.created_at <= now <= task.deadline_at
    if not task_window_valid:
        blockers.append("TASK_NOT_CURRENT_OR_DEADLINE_EXCEEDED")

    duplicate_stages: set[str] = set()
    for receipt in receipts:
        if receipt.stage in by_stage:
            duplicate_stages.add(receipt.stage)
            blockers.append(f"DUPLICATE_STAGE_RECEIPT:{receipt.stage}")
            continue
        by_stage[receipt.stage] = receipt

    unknown = set(by_stage) - set(STAGE_ORDER)
    if unknown:
        blockers.append("UNKNOWN_STAGE_RECEIPT")

    total_compute = sum(item.compute_units for item in by_stage.values())
    total_calls = sum(item.external_calls for item in by_stage.values())
    total_spend = sum(item.external_spend_micros for item in by_stage.values())
    budget_valid = True
    if total_compute > task.budget.compute_units:
        blockers.append("COMPUTE_BUDGET_EXCEEDED")
        budget_valid = False
    if total_calls > task.budget.external_calls:
        blockers.append("EXTERNAL_CALL_BUDGET_EXCEEDED")
        budget_valid = False
    if total_spend > task.budget.external_spend_micros:
        blockers.append("EXTERNAL_SPEND_BUDGET_EXCEEDED")
        budget_valid = False

    prior_ok = task_window_valid and budget_valid and not duplicate_stages
    paper_no_trade = False
    stage_rejected = False
    last_recorded_at = task.created_at

    for stage in STAGE_ORDER:
        receipt = by_stage.get(stage)
        if receipt is None:
            blocked.append(stage)
            blockers.append(f"MISSING_STAGE_RECEIPT:{stage}")
            prior_ok = False
            continue

        stage_evidence_valid = stage not in duplicate_stages
        if receipt.producer_commit_sha != task.source_commit_sha:
            blockers.append(f"PRODUCER_SHA_MISMATCH:{stage}")
            stage_evidence_valid = False
        if receipt.recorded_at < last_recorded_at or receipt.recorded_at > now:
            blockers.append(f"RECEIPT_CLOCK_INVALID:{stage}")
            stage_evidence_valid = False
        last_recorded_at = max(last_recorded_at, receipt.recorded_at)
        if now - receipt.recorded_at > task.maximum_evidence_age_seconds:
            blockers.append(f"STALE_EVIDENCE:{stage}")
            stage_evidence_valid = False
        if receipt.expires_at is not None and now >= receipt.expires_at:
            blockers.append(f"EXPIRED_EVIDENCE:{stage}")
            stage_evidence_valid = False
        if not set(receipt.source_ids).issubset(task.source_allowlist):
            blockers.append(f"SOURCE_NOT_ALLOWLISTED:{stage}")
            stage_evidence_valid = False
        if stage != "independent_evaluation" and not receipt.source_ids:
            blockers.append(f"SOURCE_PROVENANCE_MISSING:{stage}")
            stage_evidence_valid = False
        if stage == "independent_evaluation" and receipt.reviewer_commit_sha == task.source_commit_sha:
            blockers.append("EVALUATOR_NOT_INDEPENDENT")
            stage_evidence_valid = False

        if not stage_evidence_valid:
            blocked.append(stage)
            prior_ok = False
            continue

        if not prior_ok:
            blocked.append(stage)
            blockers.append(f"UPSTREAM_STAGE_NOT_ACCEPTED:{stage}")
            continue

        if receipt.outcome is StageOutcome.ACCEPTED:
            accepted.append(stage)
        elif receipt.outcome is StageOutcome.NO_TRADE and stage == "paper_replay":
            accepted.append(stage)
            paper_no_trade = True
        else:
            blocked.append(stage)
            if receipt.outcome is StageOutcome.REJECTED:
                stage_rejected = True
                blockers.extend(receipt.blocker_codes)
                blockers.append(f"STAGE_REJECTED:{stage}")
            elif receipt.outcome in {StageOutcome.BLOCKED, StageOutcome.UNKNOWN}:
                blockers.extend(receipt.blocker_codes)
                blockers.append(f"STAGE_NOT_ACCEPTED:{stage}")
            elif receipt.outcome is StageOutcome.NO_TRADE:
                blockers.append(f"NO_TRADE_NOT_VALID_FOR_STAGE:{stage}")
            prior_ok = False

    # Final evaluator and export cannot be accepted without all preceding stages.
    if "independent_evaluation" in accepted:
        reviewer = by_stage["independent_evaluation"]
        if not reviewer.independent_review or not reviewer.reviewer_commit_sha:
            blockers.append("INDEPENDENT_EVALUATION_NOT_PROVEN")

    if stage_rejected:
        status = WorkflowStatus.REJECTED
    elif blockers:
        status = WorkflowStatus.BLOCKED
    elif paper_no_trade:
        status = WorkflowStatus.NO_TRADE
    else:
        status = WorkflowStatus.ACCEPTED

    body = {
        "schema_version": RESULT_SCHEMA_VERSION,
        "task": task.to_dict(),
        "status": status.value,
        "accepted_stages": accepted,
        "blocked_stages": blocked,
        "blocker_codes": sorted(set(blockers)),
        "total_compute_units": total_compute,
        "total_external_calls": total_calls,
        "external_spend_micros": total_spend,
        "execution_authority": "NONE",
        "live_enabled": False,
        "sign_enabled": False,
        "send_enabled": False,
    }
    return WorkflowDecision(
        schema_version=RESULT_SCHEMA_VERSION,
        task_id=task.task_id,
        status=status,
        accepted_stages=tuple(accepted),
        blocked_stages=tuple(blocked),
        blocker_codes=tuple(sorted(set(blockers))),
        total_compute_units=total_compute,
        total_external_calls=total_calls,
        external_spend_micros=total_spend,
        execution_authority="NONE",
        live_enabled=False,
        sign_enabled=False,
        send_enabled=False,
        workflow_hash=_hash(body),
    )
