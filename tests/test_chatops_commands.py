from __future__ import annotations

from datetime import datetime, timedelta, timezone
import json
import unittest
import uuid

from scripts.validate_chatops_request import OWNER_ID, validate_event
from scripts.validate_chatops_vps_status import sanitize_status


class ChatOpsRequestTests(unittest.TestCase):
    def setUp(self) -> None:
        self.now = datetime(2027, 1, 2, 0, 0, tzinfo=timezone.utc)

    def event(self, *, action: str = "CHECK_REPO", user_id: int = OWNER_ID) -> dict:
        issued = self.now - timedelta(seconds=5)
        expires = self.now + timedelta(minutes=5)
        request = {
            "schema_version": "krypton.chatops-command.v1",
            "request_id": str(uuid.uuid4()),
            "action": action,
            "issued_at": issued.isoformat().replace("+00:00", "Z"),
            "expires_at": expires.isoformat().replace("+00:00", "Z"),
        }
        return {
            "issue": {
                "number": 123,
                "title": f"[OPS] {action}",
                "body": json.dumps(request),
                "html_url": "https://github.com/BobIvans/studious-pancake/issues/123",
                "user": {"id": user_id},
            }
        }

    def test_owner_can_request_allowlisted_repo_check(self) -> None:
        result = validate_event(self.event(), now=self.now)
        self.assertTrue(result["valid"])
        self.assertEqual(result["action"], "CHECK_REPO")

    def test_owner_can_request_read_only_vps_status(self) -> None:
        result = validate_event(self.event(action="GET_VPS_STATUS"), now=self.now)
        self.assertEqual(result["action"], "GET_VPS_STATUS")

    def test_rejects_non_owner(self) -> None:
        with self.assertRaisesRegex(ValueError, "ISSUE_AUTHOR_NOT_AUTHORIZED"):
            validate_event(self.event(user_id=1), now=self.now)

    def test_rejects_action_not_in_allowlist(self) -> None:
        event = self.event()
        request = json.loads(event["issue"]["body"])
        request["action"] = "RUN_ARBITRARY_SHELL"
        event["issue"]["body"] = json.dumps(request)
        with self.assertRaisesRegex(ValueError, "ACTION_NOT_ALLOWED"):
            validate_event(event, now=self.now)

    def test_rejects_mismatched_title_and_payload(self) -> None:
        event = self.event()
        event["issue"]["title"] = "[OPS] GET_VPS_STATUS"
        with self.assertRaisesRegex(ValueError, "ACTION_NOT_ALLOWED"):
            validate_event(event, now=self.now)

    def test_rejects_expired_request(self) -> None:
        event = self.event()
        request = json.loads(event["issue"]["body"])
        request["expires_at"] = (self.now - timedelta(seconds=1)).isoformat()
        event["issue"]["body"] = json.dumps(request)
        with self.assertRaisesRegex(ValueError, "REQUEST_EXPIRED"):
            validate_event(event, now=self.now)


class VPSStatusTests(unittest.TestCase):
    def test_returns_only_safe_fields(self) -> None:
        payload = {
            "schema_version": "studious-pancake.vps-status.v1",
            "observed_at": "2027-01-02T00:00:00Z",
            "release_id": "123-1",
            "image_uri": (
                "europe-west4-docker.pkg.dev/example-project/"
                "studious-pancake/runtime@sha256:" + "a" * 64
            ),
            "container_state": "healthy",
            "live_enabled": False,
            "signer_reachable": False,
            "sender_reachable": False,
            "transactions_sent": 0,
            "last_error_code": None,
            "private_key": "must-be-discarded",
        }
        sanitized = sanitize_status(payload)
        self.assertNotIn("private_key", sanitized)
        self.assertFalse(sanitized["live_enabled"])

    def test_rejects_live_or_sender_enabled_status(self) -> None:
        payload = {
            "schema_version": "studious-pancake.vps-status.v1",
            "observed_at": "2027-01-02T00:00:00Z",
            "release_id": "123-1",
            "image_uri": "",
            "container_state": "healthy",
            "live_enabled": True,
            "signer_reachable": False,
            "sender_reachable": False,
            "transactions_sent": 0,
            "last_error_code": None,
        }
        with self.assertRaisesRegex(ValueError, "VPS_LIVE_FLAG_NOT_CLOSED"):
            sanitize_status(payload)


if __name__ == "__main__":
    unittest.main()
