from __future__ import annotations

from dataclasses import replace

from ..common.purview_logger import PurviewAuditLogger
from ..common.exceptions import NotificationDeliveryError
from .audit_repository import AuditListRepository
from .models import AuditLogEntry, SharePointChange
from .notification_service import NotificationService


class RiskChangeFlow:
    """Simula o Power Automate descrito no cenário 3."""

    def __init__(
        self,
        audit_repository: AuditListRepository,
        purview_logger: PurviewAuditLogger,
        notification_service: NotificationService,
    ) -> None:
        self.audit_repository = audit_repository
        self.purview_logger = purview_logger
        self.notification_service = notification_service

    def handle(self, change: SharePointChange) -> AuditLogEntry | None:
        transition = change.risk_transition
        if not transition:
            return None
        entry = AuditLogEntry.from_change(change)
        audit_item_id = self.audit_repository.record(entry)
        purview_event_id = f"purview::{audit_item_id}"
        self.purview_logger.log_inconsistency(
            reference_id=entry.reference_id,
            source="cenario3-risk-flow",
            reason="RiskLevel atualizado pelo gestor.",
            payload=entry.to_purview_payload(),
        )
        subject = f"[Portfólio PMO] Risco atualizado para {entry.current_value}"
        body = (
            "<p>O campo <strong>Risco do Projeto</strong> foi atualizado.</p>"
            f"<ul><li>Projeto: {entry.project_id}</li>"
            f"<li>Responsável: {entry.changed_by} ({entry.changed_by_email})</li>"
            f"<li>Valor anterior: {entry.previous_value}</li>"
            f"<li>Valor atual: {entry.current_value}</li></ul>"
        )
        notification_status = "delivered"
        try:
            self.notification_service.notify(
                recipients=[change.manager_email],
                subject=subject,
                body=body,
            )
        except NotificationDeliveryError as exc:
            notification_status = "failed"
            self.purview_logger.log_event(
                reference_id=entry.reference_id,
                source="cenario3-risk-flow",
                reason=str(exc),
                payload={"projectId": entry.project_id},
                event_type="notification_failure",
                severity="error",
            )
        return replace(
            entry,
            notification_status=notification_status,
            purview_event_id=purview_event_id,
            audit_item_id=audit_item_id,
        )


__all__ = ["RiskChangeFlow"]
