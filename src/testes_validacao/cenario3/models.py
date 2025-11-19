from __future__ import annotations

from dataclasses import dataclass, replace
from datetime import datetime, timezone
from typing import Any, Mapping, Optional


def _normalize(value: Any) -> str:
    if value is None:
        return ""
    return str(value).strip()


def _parse_datetime(value: str | None) -> datetime:
    if not value:
        return datetime.now(timezone.utc)
    try:
        return datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError:
        return datetime.now(timezone.utc)


@dataclass(frozen=True)
class SharePointChange:
    item_id: str
    project_id: str
    changed_by: str
    changed_by_email: str
    timestamp: datetime
    before: Mapping[str, Any]
    after: Mapping[str, Any]

    @classmethod
    def from_graph_payload(
        cls,
        payload: Mapping[str, Any],
        previous_fields: Mapping[str, Any],
    ) -> "SharePointChange":
        fields = payload.get("fields", {})
        user_info = payload.get("lastModifiedBy", {}).get("user", {})
        return cls(
            item_id=_normalize(payload.get("id")),
            project_id=_normalize(fields.get("ProjectId")),
            changed_by=_normalize(user_info.get("displayName") or fields.get("ModifiedBy")),
            changed_by_email=_normalize(user_info.get("email") or fields.get("ManagerEmail")),
            timestamp=_parse_datetime(payload.get("lastModifiedDateTime")),
            before=previous_fields or {},
            after=fields,
        )

    @property
    def risk_transition(self) -> tuple[str, str] | None:
        before = _normalize(self.before.get("RiskLevel")).lower()
        after = _normalize(self.after.get("RiskLevel")).lower()
        if not before and after:
            return ("", after)
        if before == after:
            return None
        return (before, after)

    @property
    def field_transition(self) -> tuple[str, str, str] | None:
        """
        Detecta transição em qualquer campo crítico.

        Returns:
            Tupla (field_name, before_value, after_value) ou None se não houver mudança
        """
        # Campos críticos a monitorar
        critical_fields = ['RiskLevel', 'status', 'budget', 'deadline', 'Status', 'Budget', 'Deadline']

        for field in critical_fields:
            before = _normalize(self.before.get(field))
            after = _normalize(self.after.get(field))

            # Se encontrou mudança neste campo
            if before or after:
                # Normaliza para lowercase para comparação
                before_lower = before.lower() if before else ""
                after_lower = after.lower() if after else ""

                # Se são diferentes, há transição
                if before_lower != after_lower:
                    return (field, before_lower, after_lower)

        return None

    @property
    def changed_field_name(self) -> str | None:
        """Retorna o nome do campo que foi alterado"""
        transition = self.field_transition
        return transition[0] if transition else None

    @property
    def manager_email(self) -> str:
        return _normalize(self.after.get("ManagerEmail") or self.changed_by_email)


@dataclass(frozen=True)
class AuditLogEntry:
    reference_id: str
    project_id: str
    field_name: str
    previous_value: str
    current_value: str
    changed_by: str
    changed_by_email: str
    changed_at: datetime
    notification_status: str = "pending"
    purview_event_id: Optional[str] = None
    audit_item_id: Optional[str] = None

    @classmethod
    def from_change(cls, change: SharePointChange) -> "AuditLogEntry":
        # Usa field_transition genérico que funciona para qualquer campo
        transition = change.field_transition
        if transition:
            field_name, before, after = transition
        else:
            # Fallback para risk_transition se não houver field_transition
            field_name = "RiskLevel"
            before, after = change.risk_transition or ("", "")

        return cls(
            reference_id=change.item_id,
            project_id=change.project_id,
            field_name=field_name,
            previous_value=before or "não informado",
            current_value=after or "não informado",
            changed_by=change.changed_by,
            changed_by_email=change.changed_by_email,
            changed_at=change.timestamp,
        )

    def mark_notified(self, status: str, purview_event_id: str | None = None, audit_item_id: str | None = None) -> "AuditLogEntry":
        return replace(
            self,
            notification_status=status,
            purview_event_id=purview_event_id or self.purview_event_id,
            audit_item_id=audit_item_id or self.audit_item_id,
        )

    def to_sharepoint_fields(self) -> dict[str, Any]:
        return {
            "ReferenceId": self.reference_id,
            "ProjectId": self.project_id,
            "FieldName": self.field_name,
            "PreviousValue": self.previous_value,
            "CurrentValue": self.current_value,
            "ChangedBy": self.changed_by,
            "ChangedByEmail": self.changed_by_email,
            "ChangedAt": self.changed_at.isoformat(),
            "NotificationStatus": self.notification_status,
        }

    def to_purview_payload(self) -> dict[str, Any]:
        return {
            "referenceId": self.reference_id,
            "projectId": self.project_id,
            "field": self.field_name,
            "previousValue": self.previous_value,
            "currentValue": self.current_value,
            "changedBy": self.changed_by,
            "changedByEmail": self.changed_by_email,
            "changedAt": self.changed_at.isoformat(),
        }


__all__ = ["SharePointChange", "AuditLogEntry"]
