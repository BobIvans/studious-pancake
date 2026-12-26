"""Tests for the read-only, SHA-bound RepoIntel capsule exporter."""

from __future__ import annotations

import json
from pathlib import Path

from src.intelligence.repo_graph.graph_build import build_graph
from src.intelligence.repo_graph.service import QueryBackend
from src.intelligence.universal_data_plane.export_cli import main

import pytest

from tests.intelligence.test_repo_graph import fixture_repo  # noqa: F401


def _args(fixture_repo: Path, state: Path, out: Path, sha: str) -> list[str]:
    return [
        "--repo",
        str(fixture_repo),
        "--state-root",
        str(state),
        "--ref",
        sha,
        "--task",
        "Trace the function and its related tests",
        "--budget-tokens",
        "2000",
        "--out",
        str(out),
    ]



def test_query_backend_rejects_invalid_budget_tokens(
    fixture_repo: Path, tmp_path: Path
) -> None:
    state = tmp_path / "state"
    graph = build_graph(fixture_repo, state)
    backend = QueryBackend(str(state), str(fixture_repo))

    for invalid_budget in (0, -1, False, True, 1.5):
        with pytest.raises(
            ValueError, match="budget_tokens must be a positive integer or None"
        ):
            backend.task_context(
                "Trace the function and its related tests",
                repo_sha=graph["repo_sha"],
                budget_tokens=invalid_budget,  # type: ignore[arg-type]
            )


def test_export_cli_creates_fresh_hash_bound_capsule(
    fixture_repo: Path,
    tmp_path: Path,
    capsys,
) -> None:
    state = tmp_path / "state"
    graph = build_graph(fixture_repo, state)
    out = tmp_path / "context.json"

    assert main(_args(fixture_repo, state, out, graph["repo_sha"])) == 0
    receipt = json.loads(capsys.readouterr().out)
    capsule = json.loads(out.read_text(encoding="utf-8"))

    assert receipt["status"] == "EXPORTED"
    assert receipt["freshness"] == "FRESH"
    assert receipt["repo_sha"] == graph["repo_sha"]
    assert capsule["pack_sha256"] == receipt["pack_sha256"]
    assert capsule["envelope"]["repo_sha"] == graph["repo_sha"]
    assert capsule["contents"]


def test_export_refuses_to_build_or_refresh_missing_graph(
    fixture_repo: Path,
    tmp_path: Path,
    capsys,
) -> None:
    out = tmp_path / "missing.json"
    assert main(_args(fixture_repo, tmp_path / "empty-state", out, "HEAD")) == 2
    assert not out.exists()
    assert "not fresh" in capsys.readouterr().err.lower()


def test_export_refuses_output_inside_source_repository(
    fixture_repo: Path,
    tmp_path: Path,
    capsys,
) -> None:
    state = tmp_path / "state"
    graph = build_graph(fixture_repo, state)
    out = fixture_repo / "should-not-be-written.json"

    assert main(_args(fixture_repo, state, out, graph["repo_sha"])) == 2
    assert not out.exists()
    assert "outside the source repository" in capsys.readouterr().err


def test_export_refuses_overwrite_without_explicit_flag(
    fixture_repo: Path,
    tmp_path: Path,
    capsys,
) -> None:
    state = tmp_path / "state"
    graph = build_graph(fixture_repo, state)
    out = tmp_path / "existing.json"
    out.write_text("keep", encoding="utf-8")

    assert main(_args(fixture_repo, state, out, graph["repo_sha"])) == 2
    assert out.read_text(encoding="utf-8") == "keep"
