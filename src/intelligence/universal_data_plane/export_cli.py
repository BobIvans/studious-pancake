"""Export a bounded, immutable, SHA-bound RepoIntel context capsule.

The exporter delegates retrieval to the canonical UniversalDataPlane. It does
not build or refresh indexes, access the network, mutate source repositories,
or expose any transaction/execution capability.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

from .facade import UniversalDataPlane


class ExportError(Exception):
    """A fail-closed context export refusal."""


def _inside(path: Path, parent: Path) -> bool:
    try:
        path.relative_to(parent)
        return True
    except ValueError:
        return False


def export_task_context(
    *,
    repo: Path,
    state_root: Path,
    ref: str,
    task: str,
    budget_tokens: int,
    out: Path,
    must_include_refs: tuple[str, ...] = (),
    exclude_refs: tuple[str, ...] = (),
    overwrite: bool = False,
) -> dict[str, Any]:
    """Export a context pack only from an already-built, fresh graph."""
    repo_root = repo.expanduser().resolve(strict=True)
    state = state_root.expanduser().resolve()
    target = out.expanduser().resolve()

    if not repo_root.is_dir():
        raise ExportError(f"repository root is not a directory: {repo_root}")
    if not task.strip():
        raise ExportError("task must not be empty")
    if budget_tokens < 1:
        raise ExportError("budget_tokens must be positive")
    if _inside(target, repo_root):
        raise ExportError("output must be outside the source repository")
    if target.exists() and not overwrite:
        raise ExportError(f"output already exists (pass --overwrite): {target}")

    plane = UniversalDataPlane(str(state), str(repo_root))
    resolved = plane.resolve_repo_ref(ref, auto_refresh=False)
    freshness = resolved.get("freshness", {})
    if freshness.get("status") != "FRESH":
        raise ExportError(
            "RepoIntel graph is not fresh for the requested ref; "
            "build and verify it explicitly before exporting "
            f"(status={freshness.get('status', 'UNKNOWN')})"
        )

    repo_sha = str(resolved.get("repo_sha") or "")
    envelope = plane.task_context(
        task,
        repo_sha=repo_sha,
        budget_tokens=budget_tokens,
        must_include_refs=list(must_include_refs),
        exclude_refs=list(exclude_refs),
    )
    if envelope.get("repo_sha") != repo_sha:
        raise ExportError("task context SHA differs from the resolved commit")
    if envelope.get("freshness", {}).get("status") != "FRESH":
        raise ExportError("task context freshness is not FRESH")
    if envelope.get("status") not in {"FRESH", "BUDGET_LIMITED"}:
        raise ExportError(
            "task context is not exportable "
            f"(status={envelope.get('status', 'UNKNOWN')})"
        )

    receipt = plane.export_context_pack(envelope, target)
    if not target.is_file():
        raise ExportError("context export did not create its output file")
    payload = json.loads(target.read_text(encoding="utf-8"))
    if payload.get("pack_sha256") != receipt.get("pack_sha256"):
        raise ExportError("exported capsule checksum does not match the receipt")

    return {
        "schema": "studious.repo-intel-export-receipt.v1",
        "status": "EXPORTED",
        "repo": str(repo_root),
        "repo_sha": repo_sha,
        "repo_ref": ref,
        "task": task,
        "context_status": envelope["status"],
        "freshness": "FRESH",
        "pack_sha256": receipt["pack_sha256"],
        "refs": receipt["refs"],
        "path": str(target),
        "budget_tokens": budget_tokens,
        "auto_refresh": False,
        "label": "READ_ONLY_CONTEXT_CAPSULE",
    }


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", type=Path, required=True)
    parser.add_argument("--state-root", type=Path, required=True)
    parser.add_argument("--ref", default="HEAD", help="branch, tag or exact commit SHA")
    parser.add_argument("--task", required=True)
    parser.add_argument("--budget-tokens", type=int, default=2_000)
    parser.add_argument("--must-include-ref", action="append", default=[])
    parser.add_argument("--exclude-ref", action="append", default=[])
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--overwrite", action="store_true")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        receipt = export_task_context(
            repo=args.repo,
            state_root=args.state_root,
            ref=args.ref,
            task=args.task,
            budget_tokens=args.budget_tokens,
            out=args.out,
            must_include_refs=tuple(args.must_include_ref),
            exclude_refs=tuple(args.exclude_ref),
            overwrite=args.overwrite,
        )
    except (ExportError, OSError, ValueError, KeyError) as exc:
        print(
            json.dumps({"status": "BLOCKED", "error": str(exc)}, sort_keys=True),
            file=sys.stderr,
        )
        return 2
    print(json.dumps(receipt, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
