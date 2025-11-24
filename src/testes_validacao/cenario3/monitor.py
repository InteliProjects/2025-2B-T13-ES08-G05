from __future__ import annotations

import argparse
import os
from typing import Any
from pathlib import Path

from ..common.purview_logger import FileAuditSink, PurviewAuditLogger
from ..common.sharepoint_gateway import SharePointListGateway
from .audit_repository import AuditListRepository
from .models import SharePointChange
from .notification_service import NotificationService
from .power_automate_flow import RiskChangeFlow


class FileDeltaTokenStore:
    """Persiste o delta token para execuções contínuas."""

    def __init__(self, path: str | Path) -> None:
        self.path = Path(path)
        self.path.parent.mkdir(parents=True, exist_ok=True)

    def load(self) -> str | None:
        if not self.path.exists():
            return None
        return self.path.read_text(encoding="utf-8").strip() or None

    def save(self, token: str) -> None:
        self.path.write_text(token, encoding="utf-8")


class RiskChangeMonitor:
    """Monitora alterações no portfólio e executa o fluxo de auditoria."""

    def __init__(
        self,
        portfolio_gateway: SharePointListGateway,
        flow: RiskChangeFlow,
        delta_store: FileDeltaTokenStore | None = None,
    ) -> None:
        self.portfolio_gateway = portfolio_gateway
        self.flow = flow
        self.delta_store = delta_store
        self.processed_keys: set[tuple[str, str]] = set()

    def run_once(self, delta_token: str | None = None) -> dict[str, Any]:
        token = delta_token or (self.delta_store.load() if self.delta_store else None)
        response = self.portfolio_gateway.delta(token)
        processed: list[dict[str, Any]] = []
        for item in response.get("value", []):
            if "@removed" in item:
                continue
            previous_fields = self._get_previous_fields(item["id"])
            change = SharePointChange.from_graph_payload(item, previous_fields)
            cache_key = (item["id"], change.after.get("RiskLevel", ""))
            if cache_key in self.processed_keys:
                continue
            result = self.flow.handle(change)
            if result:
                self.processed_keys.add(cache_key)
                processed.append(
                    {
                        "referenceId": result.reference_id,
                        "projectId": result.project_id,
                        "newRisk": result.current_value,
                        "auditItemId": result.audit_item_id,
                        "purviewEventId": result.purview_event_id,
                        "changedBy": result.changed_by,
                    }
                )
        delta_link = response.get("@odata.deltaLink")
        if delta_link and self.delta_store:
            self.delta_store.save(delta_link)
        return {
            "processed": processed,
            "deltaLink": delta_link,
        }

    def _get_previous_fields(self, item_id: str) -> dict:
        versions = self.portfolio_gateway.item_versions(item_id, top=2)
        if len(versions) < 2:
            return {}
        # A primeira versão no retorno é a atual, a segunda é a anterior.
        return versions[1].get("fields", {})


def build_monitor_from_env() -> RiskChangeMonitor:
    token = os.getenv("GRAPH_ACCESS_TOKEN")
    site_id = os.getenv("SHAREPOINT_SITE_ID")
    portfolio_list_id = os.getenv("SHAREPOINT_PORTFOLIO_LIST_ID")
    audit_list_id = os.getenv("SHAREPOINT_AUDIT_LIST_ID")
    sender_user_id = os.getenv("NOTIFICATION_SENDER_USER_ID")
    if not all([token, site_id, portfolio_list_id, audit_list_id, sender_user_id]):
        missing = [
            name
            for name, value in [
                ("GRAPH_ACCESS_TOKEN", token),
                ("SHAREPOINT_SITE_ID", site_id),
                ("SHAREPOINT_PORTFOLIO_LIST_ID", portfolio_list_id),
                ("SHAREPOINT_AUDIT_LIST_ID", audit_list_id),
                ("NOTIFICATION_SENDER_USER_ID", sender_user_id),
            ]
            if not value
        ]
        raise RuntimeError(f"Variáveis obrigatórias faltando: {missing}")
    portfolio_gateway = SharePointListGateway(site_id, portfolio_list_id, token)
    audit_gateway = SharePointListGateway(site_id, audit_list_id, token)
    audit_repository = AuditListRepository(audit_gateway)
    audit_log_path = os.getenv("PURVIEW_LOG_PATH", "./logs/purview-risk-flow.log")
    delta_token_path = os.getenv("DELTA_TOKEN_PATH", "./logs/portfolio-delta.token")
    purview_logger = PurviewAuditLogger(FileAuditSink(audit_log_path))
    notification_service = NotificationService(token, sender_user_id)
    flow = RiskChangeFlow(audit_repository, purview_logger, notification_service)
    delta_store = FileDeltaTokenStore(delta_token_path)
    return RiskChangeMonitor(portfolio_gateway, flow, delta_store)


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Monitora o portfólio do SharePoint e valida a rastreabilidade do cenário 3.",
    )
    parser.add_argument(
        "--delta-token",
        dest="delta_token",
        help="Token de continuação do endpoint delta.",
    )
    args = parser.parse_args()
    monitor = build_monitor_from_env()
    report = monitor.run_once(delta_token=args.delta_token)
    print(report)


if __name__ == "__main__":  # pragma: no cover
    main()
