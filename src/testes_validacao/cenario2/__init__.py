"""Componentes da seção 8.1 - Testes e Validação dos Mecanismos."""

from testes_validacao.cenario2.excel_ingestor import ExcelStatusIngestor
from testes_validacao.cenario2.indicator_comparator import PowerBIIndicatorComparator
from testes_validacao.cenario2.integrity_monitor import SharePointIntegrityMonitor
from testes_validacao.common.purview_logger import PurviewAuditLogger
from testes_validacao.cenario2.sharepoint_gateway import SharePointStatusRepository
from testes_validacao.cenario2.status_pipeline import StatusSyncPipeline, build_pipeline_from_env
from testes_validacao.cenario2.validation import StatusDatasetValidator

__all__ = [
    "ExcelStatusIngestor",
    "PowerBIIndicatorComparator",
    "SharePointIntegrityMonitor",
    "PurviewAuditLogger",
    "SharePointStatusRepository",
    "StatusSyncPipeline",
    "StatusDatasetValidator",
    "build_pipeline_from_env",
]
