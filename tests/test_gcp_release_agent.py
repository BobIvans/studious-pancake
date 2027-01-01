from __future__ import annotations

import importlib.util
from pathlib import Path
import unittest

MODULE_PATH = (
    Path(__file__).resolve().parents[1]
    / "deploy"
    / "gcp"
    / "bootstrap"
    / "release_agent.py"
)
SPEC = importlib.util.spec_from_file_location("release_agent", MODULE_PATH)
assert SPEC and SPEC.loader
release_agent = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(release_agent)


class ReleaseManifestTests(unittest.TestCase):
    def manifest(self) -> dict[str, str]:
        return {
            "schema_version": "studious-pancake.release.v1",
            "release_id": "12345-1",
            "source_sha": "a" * 40,
            "image_uri": (
                "europe-west4-docker.pkg.dev/example-project/"
                "studious-pancake/runtime@sha256:" + "b" * 64
            ),
            "created_at": __import__("datetime").datetime.now(__import__("datetime").timezone.utc).isoformat().replace("+00:00", "Z"),
        }

    def test_accepts_digest_pinned_release(self) -> None:
        result = release_agent.validate_manifest(
            self.manifest(),
            project_id="example-project",
            region="europe-west4",
            repository="studious-pancake",
        )
        self.assertEqual(result["source_sha"], "a" * 40)

    def test_rejects_mutable_tag_or_wrong_repository(self) -> None:
        manifest = self.manifest()
        manifest["image_uri"] = "docker.io/example/runtime:latest"
        with self.assertRaises(release_agent.AgentError):
            release_agent.validate_manifest(
                manifest,
                project_id="example-project",
                region="europe-west4",
                repository="studious-pancake",
            )

    def test_rejects_unknown_manifest_fields(self) -> None:
        manifest = self.manifest()
        manifest["private_key"] = "must-never-be-accepted"
        with self.assertRaises(release_agent.AgentError):
            release_agent.validate_manifest(
                manifest,
                project_id="example-project",
                region="europe-west4",
                repository="studious-pancake",
            )

    def test_rejects_bad_commit_or_digest(self) -> None:
        manifest = self.manifest()
        manifest["source_sha"] = "not-a-commit"
        with self.assertRaises(release_agent.AgentError):
            release_agent.validate_manifest(
                manifest,
                project_id="example-project",
                region="europe-west4",
                repository="studious-pancake",
            )

    def test_rejects_expired_release(self) -> None:
        manifest = self.manifest()
        manifest["created_at"] = "2020-01-01T00:00:00Z"
        with self.assertRaises(release_agent.AgentError):
            release_agent.validate_manifest(
                manifest,
                project_id="example-project",
                region="europe-west4",
                repository="studious-pancake",
            )


if __name__ == "__main__":
    unittest.main()
