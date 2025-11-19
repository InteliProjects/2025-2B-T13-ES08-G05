from __future__ import annotations

from testes_validacao.common.exceptions import AuditLogError
from testes_validacao.common.sharepoint_gateway import SharePointListGateway
from testes_validacao.cenario3.models import AuditLogEntry


class AuditListRepository:
    """Responsável por registrar e consultar logs de auditoria no SharePoint."""

    def __init__(self, gateway: SharePointListGateway) -> None:
        self.gateway = gateway

    def record(self, entry: AuditLogEntry) -> str:
        try:
            return self.gateway.create_item(entry.to_sharepoint_fields())
        except Exception as exc:  # pragma: no cover - depende de IO real
            raise AuditLogError(f"Falha ao registrar auditoria: {exc}") from exc

    def fetch_recent(self, top: int = 50) -> list[dict]:
        items = self.gateway.list_items()
        return items[:top]


__all__ = ["AuditListRepository"]
