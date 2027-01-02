from __future__ import annotations

from dataclasses import replace

import pytest

from src.research.flashloan_workflow import (
    ResearchStageReceipt,
    ResearchTaskBudget,
    ResearchTaskPacket,
    ResearchWorkflowError,
    StageOutcome,
    WorkflowStatus,
    STAGE_ORDER,
    evaluate_research_workflow,
)

SOURCE_SHA = "a" * 40
CONTROL_SHA = "b" * 40
REVIEW_SHA = "c" * 40
HASH = "d" * 64
NOW = 1_798_844_400
SOURCES = ("jupiter", "raydium", "kamino", "repo-intel")
CAPABILITIES = (
    "market_read",
    "repo_intel_read",
    "asset_identity_read",
    "capital_read",
    "unsigned_builder_audit",
    "simulation",
    "paper_shadow",
    "independent_review",
    "repo_intel_export",
)


def task(**overrides) -> ResearchTaskPacket:
    values = {
        "task_id": "research-001",
        "idempotency_key": HASH,
        "objective": "Evaluate sender-free flashloan arbitrage research hypotheses.",
        "repository": "BobIvans/studious-pancake",
        "source_commit_sha": SOURCE_SHA,
        "control_plane_repository": "BobIvans/miniature-infrence",
        "control_plane_commit_sha": CONTROL_SHA,
        "created_at": NOW - 10,
        "deadline_at": NOW + 300,
        "maximum_evidence_age_seconds": 120,
        "source_allowlist": SOURCES,
        "capability_allowlist": CAPABILITIES,
        "budget": ResearchTaskBudget(
            wall_clock_seconds=600,
            compute_units=100,
            external_calls=20,
            external_spend_micros=0,
        ),
    }
    values.update(overrides)
    return ResearchTaskPacket(**values)


def receipts(*, paper_outcome=StageOutcome.ACCEPTED, overrides=None):
    overrides = overrides or {}
    result = []
    for index, stage in enumerate(STAGE_ORDER):
        options = {
            "stage": stage,
            "outcome": StageOutcome.ACCEPTED,
            "producer_commit_sha": SOURCE_SHA,
            "recorded_at": NOW - 8 + index,
            "source_ids": ("jupiter",) if stage != "independent_evaluation" else (),
            "artifact_hashes": (HASH,),
            "compute_units": 5,
            "external_calls": 1,
        }
        if stage == "paper_replay":
            options["outcome"] = paper_outcome
        if stage == "independent_evaluation":
            options.update(
                reviewer_id="miniature-independent-evaluator",
                reviewer_commit_sha=REVIEW_SHA,
                independent_review=True,
            )
        options.update(overrides.get(stage, {}))
        result.append(ResearchStageReceipt(**options))
    return tuple(result)


def test_complete_workflow_is_accepted_and_has_no_execution_authority():
    decision = evaluate_research_workflow(task(), receipts(), now=NOW)
    assert decision.status is WorkflowStatus.ACCEPTED
    assert decision.accepted_stages == STAGE_ORDER
    assert decision.execution_authority == "NONE"
    assert decision.live_enabled is False
    assert decision.sign_enabled is False
    assert decision.send_enabled is False
    assert len(decision.workflow_hash) == 64


def test_paper_no_trade_is_preserved_as_valid_terminal_research_outcome():
    decision = evaluate_research_workflow(
        task(), receipts(paper_outcome=StageOutcome.NO_TRADE), now=NOW
    )
    assert decision.status is WorkflowStatus.NO_TRADE
    assert "paper_replay" in decision.accepted_stages
    assert "independent_evaluation" in decision.accepted_stages


def test_missing_stage_blocks_downstream_receipts():
    items = tuple(item for item in receipts() if item.stage != "capital_evidence")
    decision = evaluate_research_workflow(task(), items, now=NOW)
    assert decision.status is WorkflowStatus.BLOCKED
    assert "MISSING_STAGE_RECEIPT:capital_evidence" in decision.blocker_codes
    assert "UPSTREAM_STAGE_NOT_ACCEPTED:builder_conformance" in decision.blocker_codes


def test_unknown_stale_and_expired_evidence_fail_closed():
    items = list(receipts())
    items[0] = replace(items[0], outcome=StageOutcome.UNKNOWN)
    decision = evaluate_research_workflow(task(), items, now=NOW)
    assert decision.status is WorkflowStatus.BLOCKED
    assert "STALE_EVIDENCE:source_dossier" not in decision.blocker_codes
    assert "STAGE_NOT_ACCEPTED:source_dossier" in decision.blocker_codes

    items = list(receipts())
    items[0] = replace(items[0], recorded_at=NOW - 500)
    decision = evaluate_research_workflow(task(), items, now=NOW)
    assert "STALE_EVIDENCE:source_dossier" in decision.blocker_codes

    items = list(receipts())
    items[0] = replace(items[0], expires_at=NOW)
    decision = evaluate_research_workflow(task(), items, now=NOW)
    assert "EXPIRED_EVIDENCE:source_dossier" in decision.blocker_codes


def test_wrong_commit_and_unallowlisted_source_are_rejected():
    items = list(receipts())
    items[1] = replace(items[1], producer_commit_sha=REVIEW_SHA)
    items[2] = replace(items[2], source_ids=("unknown-lender",))
    decision = evaluate_research_workflow(task(), items, now=NOW)
    assert "PRODUCER_SHA_MISMATCH:identity_state" in decision.blocker_codes
    assert "SOURCE_NOT_ALLOWLISTED:capital_evidence" in decision.blocker_codes


def test_independent_evaluator_must_use_a_distinct_commit():
    items = list(receipts())
    items[-2] = replace(items[-2], reviewer_commit_sha=SOURCE_SHA)
    decision = evaluate_research_workflow(task(), items, now=NOW)
    assert "EVALUATOR_NOT_INDEPENDENT" in decision.blocker_codes


def test_budget_overrun_blocks_acceptance():
    items = list(receipts())
    items = [replace(item, compute_units=100) for item in items]
    decision = evaluate_research_workflow(task(), items, now=NOW)
    assert "COMPUTE_BUDGET_EXCEEDED" in decision.blocker_codes


def test_duplicate_stage_receipt_is_never_silently_overwritten():
    items = receipts()
    decision = evaluate_research_workflow(task(), items + (items[0],), now=NOW)
    assert "DUPLICATE_STAGE_RECEIPT:source_dossier" in decision.blocker_codes


def test_paid_spend_and_capability_escalation_are_forbidden():
    with pytest.raises(ResearchWorkflowError, match="PAID_EXTERNAL_SPEND_FORBIDDEN"):
        ResearchTaskBudget(60, 10, 5, external_spend_micros=1)
    with pytest.raises(ResearchWorkflowError, match="CAPABILITY_ALLOWLIST_INVALID"):
        task(capability_allowlist=CAPABILITIES + ("sign_transaction",))


def test_deadline_must_fit_the_task_budget():
    with pytest.raises(ResearchWorkflowError, match="TASK_DEADLINE_OUTSIDE_BUDGET"):
        task(deadline_at=NOW + 601)


def test_future_receipt_and_out_of_window_task_block():
    items = list(receipts())
    items[0] = replace(items[0], recorded_at=NOW + 1)
    decision = evaluate_research_workflow(task(), items, now=NOW)
    assert "RECEIPT_CLOCK_INVALID:source_dossier" in decision.blocker_codes
    decision = evaluate_research_workflow(task(), receipts(), now=NOW + 301)
    assert decision.status is WorkflowStatus.BLOCKED
    assert "TASK_NOT_CURRENT_OR_DEADLINE_EXCEEDED" in decision.blocker_codes


def test_no_trade_is_not_valid_for_source_or_capital_stages():
    items = list(receipts())
    items[0] = replace(
        items[0],
        outcome=StageOutcome.NO_TRADE,
        artifact_hashes=(),
        blocker_codes=(),
    )
    decision = evaluate_research_workflow(task(), items, now=NOW)
    assert "NO_TRADE_NOT_VALID_FOR_STAGE:source_dossier" in decision.blocker_codes


def test_invalid_upstream_evidence_blocks_current_and_downstream_stages():
    items = list(receipts())
    items[0] = replace(items[0], producer_commit_sha=REVIEW_SHA)
    decision = evaluate_research_workflow(task(), items, now=NOW)
    assert "source_dossier" in decision.blocked_stages
    assert "identity_state" in decision.blocked_stages
    assert "capital_evidence" in decision.blocked_stages
    assert "PRODUCER_SHA_MISMATCH:source_dossier" in decision.blocker_codes
    assert decision.accepted_stages == ()


def test_duplicate_stage_receipt_invalidates_that_stage_and_downstream():
    items = receipts()
    decision = evaluate_research_workflow(task(), items + (items[0],), now=NOW)
    assert decision.status is WorkflowStatus.BLOCKED
    assert "source_dossier" in decision.blocked_stages
    assert "identity_state" in decision.blocked_stages
    assert decision.accepted_stages == ()

def test_rejected_stage_preserves_rejected_workflow_status():
    items = list(receipts())
    items[2] = replace(
        items[2],
        outcome=StageOutcome.REJECTED,
        artifact_hashes=(),
        blocker_codes=("CAPITAL_CAPACITY_UNPROVEN",),
    )
    decision = evaluate_research_workflow(task(), items, now=NOW)
    assert decision.status is WorkflowStatus.REJECTED
    assert "STAGE_REJECTED:capital_evidence" in decision.blocker_codes
    assert "builder_conformance" in decision.blocked_stages
    assert decision.execution_authority == "NONE"
    assert decision.live_enabled is False
    assert decision.sign_enabled is False
    assert decision.send_enabled is False


@pytest.mark.parametrize(
    "field, value",
    [
        ("source_allowlist", "jupiter"),
        ("source_allowlist", ["jupiter", []]),
        ("capability_allowlist", "market_read"),
    ],
)
def test_task_allowlists_reject_strings_and_unhashable_values(field, value):
    with pytest.raises(ResearchWorkflowError, match="INVALID"):
        task(**{field: value})


@pytest.mark.parametrize(
    "field, value",
    [
        ("source_ids", "jupiter"),
        ("source_ids", ("jupiter", [])),
        ("artifact_hashes", (HASH, [])),
        ("blocker_codes", ("BLOCKED", [])),
    ],
)
def test_receipt_sequences_reject_strings_and_unhashable_values(field, value):
    options = {
        "stage": "source_dossier",
        "outcome": StageOutcome.ACCEPTED,
        "producer_commit_sha": SOURCE_SHA,
        "recorded_at": NOW,
        "source_ids": ("jupiter",),
        "artifact_hashes": (HASH,),
        "compute_units": 1,
        "external_calls": 0,
    }
    options[field] = value
    with pytest.raises(ResearchWorkflowError, match="INVALID"):
        ResearchStageReceipt(**options)

@pytest.mark.parametrize("receipts", ["receipt", b"receipt", bytearray(b"receipt"), None])
def test_evaluator_rejects_non_sequence_receipt_collections(receipts):
    with pytest.raises(ResearchWorkflowError, match="RECEIPT_SEQUENCE_INVALID"):
        evaluate_research_workflow(task(), receipts, now=NOW)


@pytest.mark.parametrize("receipts", [[None], ["not-a-receipt"], [object()]])
def test_evaluator_rejects_malformed_receipt_items(receipts):
    with pytest.raises(ResearchWorkflowError, match="RECEIPT_ITEM_INVALID"):
        evaluate_research_workflow(task(), receipts, now=NOW)


def test_evaluator_rejects_wrong_task_packet_type():
    with pytest.raises(ResearchWorkflowError, match="TASK_PACKET_INVALID"):
        evaluate_research_workflow(object(), receipts(), now=NOW)
