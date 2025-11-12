"""Componentes da seção 8.1 - Testes e Validação dos Mecanismos."""

from .excel_ingestor import ExcelStatusIngestor
from .indicator_comparator import PowerBIIndicatorComparator
from .integrity_monitor import SharePointIntegrityMonitor
from ..common.purview_logger import PurviewAuditLogger
from .sharepoint_gateway import SharePointStatusRepository
from .status_pipeline import StatusSyncPipeline, build_pipeline_from_env
from .validation import StatusDatasetValidator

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
