from __future__ import annotations

from collections import Counter
from typing import Iterable

from ..common.exceptions import IndicatorDriftError
from .models import ProjectStatusRecord


class PowerBIIndicatorComparator:
    """Compara indicadores calculados localmente com o observado no SharePoint/Power BI."""

    def __init__(self, tolerance: float = 0.5, tolerance_by_metric: dict[str, float] | None = None) -> None:
        self.tolerance = tolerance
        self.tolerance_by_metric = tolerance_by_metric or {}

    def compare(
        self,
        source_records: Iterable[ProjectStatusRecord],
        sharepoint_snapshot: list[dict],
    ) -> dict:
        source_metrics = self._summarize_records(source_records)
        target_metrics = self._summarize_sharepoint(sharepoint_snapshot)
        drifts = self._calculate_drift(source_metrics, target_metrics)
        blocking = [
            metric
            for metric, drift in drifts.items()
            if abs(drift) > self._tolerance_for(metric)
        ]
        if blocking:
            tolerances = {metric: self._tolerance_for(metric) for metric in blocking}
            raise IndicatorDriftError(
                f"Divergência detectada nos indicadores: {blocking}, tolerâncias {tolerances}."
            )
        return drifts

    def _summarize_records(self, records: Iterable[ProjectStatusRecord]) -> dict:
        records_list = list(records)
        total = len(records_list)
        if total == 0:
            return {
                "total_projects": 0,
                "avg_physical_progress": 0.0,
                "avg_financial_progress": 0.0,
                "risk_distribution": {},
            }
        avg_physical = sum(r.physical_progress for r in records_list) / total
        avg_financial = sum(r.financial_progress for r in records_list) / total
        distribution = Counter(r.risk_level.lower() for r in records_list)
        for key in distribution:
            distribution[key] = round((distribution[key] / total) * 100, 2)
        return {
            "total_projects": total,
            "avg_physical_progress": round(avg_physical, 2),
            "avg_financial_progress": round(avg_financial, 2),
            "risk_distribution": dict(distribution),
        }

    def _summarize_sharepoint(self, snapshot: list[dict]) -> dict:
        records: list[ProjectStatusRecord] = []
        for item in snapshot:
            fields = item.get("fields", {})
            records.append(
                ProjectStatusRecord.from_raw(
                    {
                        "project_id": fields.get("ProjectId"),
                        "project_name": fields.get("ProjectName"),
                        "manager_email": fields.get("ManagerEmail"),
                        "reporting_month": fields.get("ReportingMonth"),
                        "physical_progress": fields.get("PhysicalProgress"),
                        "financial_progress": fields.get("FinancialProgress"),
                        "risk_level": fields.get("RiskLevel"),
                        "notes": fields.get("Notes"),
                    }
                )
            )
        return self._summarize_records(records)

    @staticmethod
    def _calculate_drift(source: dict, target: dict) -> dict[str, float]:
        drifts: dict[str, float] = {}
        drifts["total_projects"] = target["total_projects"] - source["total_projects"]
        drifts["avg_physical_progress"] = round(
            target["avg_physical_progress"] - source["avg_physical_progress"], 2
        )
        drifts["avg_financial_progress"] = round(
            target["avg_financial_progress"] - source["avg_financial_progress"], 2
        )
        all_risks = {
            *source["risk_distribution"].keys(),
            *target["risk_distribution"].keys(),
        }
        for risk in all_risks:
            drifts[f"risk::{risk}"] = round(
                target["risk_distribution"].get(risk, 0)
                - source["risk_distribution"].get(risk, 0),
                2,
        )
        return drifts

    def _tolerance_for(self, metric: str) -> float:
        if metric.startswith("risk::"):
            return self.tolerance_by_metric.get("risk_distribution", self.tolerance)
        return self.tolerance_by_metric.get(metric, self.tolerance)


__all__ = ["PowerBIIndicatorComparator"]
