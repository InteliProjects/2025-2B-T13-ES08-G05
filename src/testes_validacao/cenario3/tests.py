from __future__ import annotations

import tempfile
import unittest

from ..common.purview_logger import PurviewAuditLogger
from ..common.exceptions import NotificationDeliveryError
from .models import AuditLogEntry
from .monitor import FileDeltaTokenStore, RiskChangeMonitor
from .power_automate_flow import RiskChangeFlow
from .notification_service import NotificationService


class DummySink:
    def __init__(self) -> None:
        self.events: list[dict] = []

    def emit(self, payload: dict) -> None:
        self.events.append(payload)


class StubGateway:
    def __init__(self, delta_payload: dict, versions: dict[str, list[dict]]) -> None:
        self.delta_payload = delta_payload
        self.versions = versions
        self.tokens: list[str | None] = []

    def delta(self, token: str | None) -> dict:
        self.tokens.append(token)
        return self.delta_payload

    def item_versions(self, item_id: str, top: int = 2) -> list[dict]:
        return self.versions.get(item_id, [])


class StubAuditRepository:
    def __init__(self) -> None:
        self.entries: list[AuditLogEntry] = []

    def record(self, entry: AuditLogEntry) -> str:
        self.entries.append(entry)
        return f"audit-{len(self.entries)}"


class StubNotificationService:
    def __init__(self) -> None:
        self.calls: list[dict] = []

    def notify(self, recipients, subject, body) -> None:
        self.calls.append({"recipients": list(recipients), "subject": subject, "body": body})


class FakeResponse:
    def __init__(self, status_code: int, text: str = "") -> None:
        self.status_code = status_code
        self.text = text


class SequenceSession:
    def __init__(self, codes: list[int]) -> None:
        self.codes = codes
        self.calls = 0

    def post(self, *args, **kwargs) -> FakeResponse:
        self.calls += 1
        code = self.codes.pop(0) if self.codes else 200
        return FakeResponse(code, "error" if code >= 400 else "")


class RiskChangeMonitorTests(unittest.TestCase):
    def test_persists_delta_and_avoids_duplicate_processing(self) -> None:
        delta_payload = {
            "value": [
                {
                    "id": "1",
                    "fields": {
                        "ProjectId": "P1",
                        "RiskLevel": "Alto",
                        "ManagerEmail": "gestor@pmo.gov",
                    },
                    "lastModifiedBy": {"user": {"displayName": "Gestor", "email": "gestor@pmo.gov"}},
                    "lastModifiedDateTime": "2024-05-01T12:00:00Z",
                }
            ],
            "@odata.deltaLink": "next-token",
        }
        versions = {
            "1": [
                {"fields": {"RiskLevel": "Alto"}},
                {"fields": {"RiskLevel": "Baixo", "ManagerEmail": "gestor@pmo.gov"}},
            ]
        }
        gateway = StubGateway(delta_payload, versions)
        audit_repo = StubAuditRepository()
        sink = DummySink()
        logger = PurviewAuditLogger(sink)
        notification = StubNotificationService()
        flow = RiskChangeFlow(audit_repo, logger, notification)
        with tempfile.TemporaryDirectory() as tmpdir:
            store = FileDeltaTokenStore(f"{tmpdir}/delta.token")
            monitor = RiskChangeMonitor(gateway, flow, store)
            first = monitor.run_once()
            self.assertIsNone(gateway.tokens[0])
            self.assertEqual(store.load(), "next-token")
            self.assertEqual(len(first["processed"]), 1)
            second = monitor.run_once()
            self.assertEqual(gateway.tokens[1], "next-token")
            self.assertEqual(len(second["processed"]), 0)


class NotificationServiceTests(unittest.TestCase):
    def test_retries_before_success(self) -> None:
        session = SequenceSession([500, 500, 200])
        service = NotificationService(
            access_token="token",
            sender_user_id="user",
            session=session,  # type: ignore[arg-type]
            max_attempts=3,
            backoff_seconds=0,
            sleep_fn=lambda _: None,
        )
        service.notify(["gestor@pmo.gov"], "Assunto", "Body")
        self.assertEqual(session.calls, 3)

    def test_raises_after_exhausting_attempts(self) -> None:
        session = SequenceSession([500, 500, 500])
        service = NotificationService(
            access_token="token",
            sender_user_id="user",
            session=session,  # type: ignore[arg-type]
            max_attempts=2,
            backoff_seconds=0,
            sleep_fn=lambda _: None,
        )
        with self.assertRaises(NotificationDeliveryError):
            service.notify(["gestor@pmo.gov"], "Assunto", "Body")
        self.assertEqual(session.calls, 2)


if __name__ == "__main__":  # pragma: no cover
    unittest.main()
