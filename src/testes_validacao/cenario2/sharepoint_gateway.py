from __future__ import annotations

from dataclasses import replace
from typing import Iterable

from ..common.sharepoint_gateway import SharePointListGateway
from .models import ProjectStatusRecord


class SharePointStatusRepository:
    """Implementa as operações específicas da lista de status no SharePoint."""

    def __init__(self, gateway: SharePointListGateway) -> None:
        self.gateway = gateway

    def existing_identity_index(self) -> dict[str, str]:
        index: dict[str, str] = {}
        for item in self.gateway.list_items():
            fields = item.get("fields", {})
            project_id = fields.get("ProjectId")
            reporting_month = fields.get("ReportingMonth")
            if not project_id or not reporting_month:
                continue
            key = f"{project_id}::{reporting_month}"
            index[key] = item["id"]
        return index

    def bulk_upsert(
        self,
        records: Iterable[ProjectStatusRecord],
        identity_index: dict[str, str] | None = None,
    ) -> list[ProjectStatusRecord]:
        updated: list[ProjectStatusRecord] = []
        identity_index = identity_index or self.existing_identity_index()
        for record in records:
            payload = record.to_sharepoint_payload()
            key = record.identity_key
            if key in identity_index:
                item_id = identity_index[key]
                self.gateway.update_item(item_id, payload)
                updated.append(replace(record, sharepoint_id=item_id))
            else:
                item_id = self.gateway.create_item(payload)
                updated.append(replace(record, sharepoint_id=item_id))
        return updated

    def fetch_all(self) -> list[dict]:
        return self.gateway.list_items()

    def mark_inconsistent(self, item_id: str, reason_code: str, reason_detail: str) -> None:
        self.gateway.update_item(
            item_id,
            {
                "StatusFlag": "inconsistente",
                "InconsistencyCode": reason_code,
                "Notes": reason_detail,
            },
        )


__all__ = ["SharePointListGateway", "SharePointStatusRepository"]
