from __future__ import annotations

import unittest

from ..common.exceptions import IndicatorDriftError
from ..common.purview_logger import PurviewAuditLogger
from .indicator_comparator import PowerBIIndicatorComparator
from .integrity_monitor import SharePointIntegrityMonitor
from .models import ProjectStatusRecord
from .validation import StatusDatasetValidator
from .sharepoint_gateway import SharePointStatusRepository


class DummySink:
    def __init__(self) -> None:
        self.events: list[dict] = []

    def emit(self, payload: dict) -> None:
        self.events.append(payload)


class DummyRepository(SharePointStatusRepository):
    def __init__(self, items: list[dict]) -> None:
        super().__init__(gateway=None)  # type: ignore[arg-type]
        self.items = items
        self.marked: list[dict] = []

    def fetch_all(self) -> list[dict]:
        return self.items

    def mark_inconsistent(self, item_id: str, reason_code: str, reason_detail: str) -> None:
        self.marked.append(
            {"item_id": item_id, "reason_code": reason_code, "reason_detail": reason_detail}
        )


class StatusDatasetValidatorTests(unittest.TestCase):
    def test_invalid_email_and_reporting_month(self) -> None:
        record = ProjectStatusRecord.from_raw(
            {
                "project_id": "1",
                "project_name": "Linha 1",
                "manager_email": "gestor",
                "reporting_month": "2024-05-15",
                "physical_progress": 10,
                "financial_progress": 20,
                "risk_level": "baixo",
            }
        )
        validator = StatusDatasetValidator()
        report = validator.validate([record])
        codes = {issue.code for issue in report.issues}
        self.assertIn("invalid_email", codes)
        self.assertIn("invalid_reporting_month", codes)


class IndicatorComparatorTests(unittest.TestCase):
    def test_drift_with_metric_tolerance(self) -> None:
        source = [
            ProjectStatusRecord.from_raw(
                {
                    "project_id": "1",
                    "project_name": "Linha 1",
                    "manager_email": "gestor@pmo.gov",
                    "reporting_month": "2024-05-01",
                    "physical_progress": 50,
                    "financial_progress": 60,
                    "risk_level": "alto",
                }
            )
        ]
        snapshot = [
            {
                "id": "1",
                "fields": {
                    "ProjectId": "1",
                    "ProjectName": "Linha 1",
                    "ManagerEmail": "gestor@pmo.gov",
                    "ReportingMonth": "2024-05-01",
                    "PhysicalProgress": 60,
                    "FinancialProgress": 60,
                    "RiskLevel": "alto",
                    "Notes": "",
                },
            }
        ]
        comparator = PowerBIIndicatorComparator(
            tolerance=10,
            tolerance_by_metric={"avg_physical_progress": 5},
        )
        with self.assertRaises(IndicatorDriftError):
            comparator.compare(source, snapshot)


class IntegrityMonitorTests(unittest.TestCase):
    def test_marks_inconsistency_with_reason_code(self) -> None:
        fields = {
            "ProjectId": "1",
            "ProjectName": "Linha 1",
            "ManagerEmail": "gestor@pmo.gov",
            "ReportingMonth": "2024-05-01",
            "PhysicalProgress": 10,
            "FinancialProgress": 10,
            "RiskLevel": "alto",
            "Notes": "",
        }
        current_checksum = ProjectStatusRecord.checksum_from_sharepoint(fields)
        item = {"id": "42", "fields": {**fields, "ExpectedChecksum": current_checksum + "x"}}
        repository = DummyRepository([item])
        sink = DummySink()
        audit_logger = PurviewAuditLogger(sink)
        monitor = SharePointIntegrityMonitor(repository, audit_logger)
        flagged = monitor.execute()
        self.assertEqual(len(flagged), 1)
        self.assertEqual(flagged[0]["reason_code"], "checksum_mismatch")
        self.assertEqual(repository.marked[0]["reason_code"], "checksum_mismatch")
        self.assertTrue(any(evt.get("eventType") == "inconsistency" for evt in sink.events))


if __name__ == "__main__":  # pragma: no cover
    unittest.main()
