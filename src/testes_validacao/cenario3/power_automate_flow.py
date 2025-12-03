from __future__ import annotations

from dataclasses import replace

from testes_validacao.common.purview_logger import PurviewAuditLogger
from testes_validacao.cenario3.audit_repository import AuditListRepository
from testes_validacao.cenario3.models import AuditLogEntry, SharePointChange
from testes_validacao.cenario3.notification_service import NotificationService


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
        # Verifica se há alguma transição de campo crítico (genérico)
        transition = change.field_transition
        if not transition:
            return None

        entry = AuditLogEntry.from_change(change)
        audit_item_id = self.audit_repository.record(entry)
        purview_event_id = f"purview::{audit_item_id}"

        # Define mensagem apropriada baseada no campo alterado
        field_name = entry.field_name
        field_labels = {
            'RiskLevel': 'Risco do Projeto',
            'status': 'Status do Projeto',
            'Status': 'Status do Projeto',
            'budget': 'Orçamento',
            'Budget': 'Orçamento',
            'deadline': 'Prazo',
            'Deadline': 'Prazo'
        }
        field_label = field_labels.get(field_name, field_name)

        self.purview_logger.log_inconsistency(
            reference_id=entry.reference_id,
            source="cenario3-risk-flow",
            reason=f"{field_label} atualizado pelo gestor.",
            payload={
                **entry.to_purview_payload(),
                "auditItemId": audit_item_id,
                "purviewEventId": purview_event_id,
            },
        )
        subject = f"[Portfólio PMO] {field_label} atualizado para {entry.current_value}"
        body = (
            f"<p>O campo <strong>{field_label}</strong> foi atualizado.</p>"
            f"<ul><li>Projeto: {entry.project_id}</li>"
            f"<li>Responsável: {entry.changed_by} ({entry.changed_by_email})</li>"
            f"<li>Valor anterior: {entry.previous_value}</li>"
            f"<li>Valor atual: {entry.current_value}</li></ul>"
        )
        self.notification_service.notify(
            recipients=[change.manager_email],
            subject=subject,
            body=body,
        )
        return replace(
            entry,
            notification_status="delivered",
            purview_event_id=purview_event_id,
            audit_item_id=audit_item_id,
        )


__all__ = ["RiskChangeFlow"]
