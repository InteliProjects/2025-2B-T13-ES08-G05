from __future__ import annotations

import argparse
import os
from pathlib import Path

from .excel_ingestor import ExcelStatusIngestor
from .indicator_comparator import PowerBIIndicatorComparator
from .integrity_monitor import SharePointIntegrityMonitor
from ..common.purview_logger import FileAuditSink, PurviewAuditLogger
from .sharepoint_gateway import SharePointListGateway, SharePointStatusRepository
from .validation import StatusDatasetValidator, ensure_valid


class StatusSyncPipeline:
    """Orquestra a leitura das planilhas e a sincronização com o SharePoint."""

    def __init__(
        self,
        ingestor: ExcelStatusIngestor,
        validator: StatusDatasetValidator,
        repository: SharePointStatusRepository,
        comparator: PowerBIIndicatorComparator,
        integrity_monitor: SharePointIntegrityMonitor,
    ) -> None:
        self.ingestor = ingestor
        self.validator = validator
        self.repository = repository
        self.comparator = comparator
        self.integrity_monitor = integrity_monitor

    def run(self, spreadsheet_path: str | Path) -> dict:
        dataset = self.ingestor.load(spreadsheet_path)
        identity_index = self.repository.existing_identity_index()
        existing_keys = set(identity_index.keys())
        report = self.validator.validate(dataset, existing_identity_keys=existing_keys)
        valid_records = ensure_valid(report)
        persisted = self.repository.bulk_upsert(valid_records, identity_index=identity_index)
        snapshot = self.repository.fetch_all()
        drifts = self.comparator.compare(persisted, snapshot)
        flagged = self.integrity_monitor.execute()
        return {
            "imported": len(persisted),
            "validation_issues": [issue.__dict__ for issue in report.issues],
            "indicator_drift": drifts,
            "flagged_records": flagged,
        }


def build_pipeline_from_env() -> StatusSyncPipeline:
    column_mapping = {
        "project_id": os.getenv("COLUMN_PROJECT_ID", "ID Projeto"),
        "project_name": os.getenv("COLUMN_PROJECT_NAME", "Nome"),
        "manager_email": os.getenv("COLUMN_MANAGER_EMAIL", "Email Gestor"),
        "reporting_month": os.getenv("COLUMN_REPORTING_MONTH", "Mês referência"),
        "physical_progress": os.getenv("COLUMN_PHYSICAL_PROGRESS", "Progresso Físico"),
        "financial_progress": os.getenv("COLUMN_FINANCIAL_PROGRESS", "Progresso Financeiro"),
        "risk_level": os.getenv("COLUMN_RISK_LEVEL", "Risco"),
        "notes": os.getenv("COLUMN_NOTES", "Observações"),
    }
    token = os.getenv("GRAPH_ACCESS_TOKEN")
    site_id = os.getenv("SHAREPOINT_SITE_ID")
    list_id = os.getenv("SHAREPOINT_LIST_ID")
    if not all([token, site_id, list_id]):
        missing = [
            name
            for name, value in [
                ("GRAPH_ACCESS_TOKEN", token),
                ("SHAREPOINT_SITE_ID", site_id),
                ("SHAREPOINT_LIST_ID", list_id),
            ]
            if not value
        ]
        raise RuntimeError(f"Variáveis obrigatórias faltando: {missing}")
    gateway = SharePointListGateway(site_id=site_id, list_id=list_id, access_token=token)
    repository = SharePointStatusRepository(gateway)
    ingestor = ExcelStatusIngestor(column_mapping=column_mapping)
    validator = StatusDatasetValidator()
    default_tolerance = float(os.getenv("DRIFT_TOLERANCE", 0.5))
    tolerance_by_metric = {
        "avg_physical_progress": float(os.getenv("DRIFT_TOLERANCE_PHYSICAL", default_tolerance)),
        "avg_financial_progress": float(os.getenv("DRIFT_TOLERANCE_FINANCIAL", default_tolerance)),
        "risk_distribution": float(os.getenv("DRIFT_TOLERANCE_RISK", default_tolerance)),
    }
    comparator = PowerBIIndicatorComparator(
        tolerance=default_tolerance,
        tolerance_by_metric=tolerance_by_metric,
    )
    audit_log_path = os.getenv("PURVIEW_LOG_PATH", "./logs/purview-integrity.log")
    audit_logger = PurviewAuditLogger(FileAuditSink(audit_log_path))
    integrity_monitor = SharePointIntegrityMonitor(repository, audit_logger)
    return StatusSyncPipeline(
        ingestor=ingestor,
        validator=validator,
        repository=repository,
        comparator=comparator,
        integrity_monitor=integrity_monitor,
    )


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Sincroniza a planilha de status dos projetos com o SharePoint."
    )
    parser.add_argument("spreadsheet", help="Caminho para a planilha XLSX enviada pelo gestor.")
    args = parser.parse_args()
    pipeline = build_pipeline_from_env()
    report = pipeline.run(args.spreadsheet)
    print(report)


if __name__ == "__main__":  # pragma: no cover
    main()
