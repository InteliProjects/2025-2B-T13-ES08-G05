from __future__ import annotations

from .models import ProjectStatusRecord
from ..common.purview_logger import PurviewAuditLogger
from .sharepoint_gateway import SharePointStatusRepository


class SharePointIntegrityMonitor:
    """Detecta alterações manuais e marca registros como inconsistentes."""

    def __init__(
        self,
        repository: SharePointStatusRepository,
        audit_logger: PurviewAuditLogger,
    ) -> None:
        self.repository = repository
        self.audit_logger = audit_logger

    def execute(self) -> list[dict[str, str]]:
        flagged: list[dict[str, str]] = []
        for item in self.repository.fetch_all():
            fields = item.get("fields", {})
            expected = fields.get("ExpectedChecksum")
            current = ProjectStatusRecord.checksum_from_sharepoint(fields)
            if not expected:
                continue
            if expected == current:
                continue
            item_id = item["id"]
            reason_code = "checksum_mismatch"
            reason = "Divergência detectada entre o valor esperado e o valor atual no SharePoint."
            flagged.append({"item_id": item_id, "reason_code": reason_code})
            self.repository.mark_inconsistent(item_id, reason_code, reason)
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
            self.audit_logger.log_remediation(
                reference_id=item_id,
                source="sharepoint-integrity-monitor",
                reason="Registro marcado como inconsistente para validação manual.",
                payload={"reasonCode": reason_code},
            )
        return flagged


__all__ = ["SharePointIntegrityMonitor"]
