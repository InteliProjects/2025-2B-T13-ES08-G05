from __future__ import annotations

from typing import Iterable

from testes_validacao.cenario2.models import ProjectStatusRecord
from testes_validacao.common.purview_logger import PurviewAuditLogger
from testes_validacao.cenario2.sharepoint_gateway import SharePointStatusRepository


class SharePointIntegrityMonitor:
    """Detecta alterações manuais e marca registros como inconsistentes."""

    def __init__(
        self,
        repository: SharePointStatusRepository,
        audit_logger: PurviewAuditLogger,
    ) -> None:
        self.repository = repository
        self.audit_logger = audit_logger

    def execute(self) -> list[str]:
        flagged: list[str] = []
        for item in self.repository.fetch_all():
            fields = item.get("fields", {})
            expected = fields.get("ExpectedChecksum")
            current = ProjectStatusRecord.checksum_from_sharepoint(fields)
            if not expected:
                continue
            if expected == current:
                continue
            item_id = item["id"]
            flagged.append(item_id)
            reason = "Divergência detectada entre o valor esperado e o valor atual no SharePoint."
            self.repository.mark_inconsistent(item_id, reason)
            self.audit_logger.log_inconsistency(
                reference_id=item_id,
                source="sharepoint-integrity-monitor",
                reason=reason,
                payload={
                    "expectedChecksum": expected,
                    "currentChecksum": current,
                    "fields": fields,
                },
            )
        return flagged


__all__ = ["SharePointIntegrityMonitor"]
