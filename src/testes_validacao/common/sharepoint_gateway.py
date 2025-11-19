from __future__ import annotations

from typing import Optional

import requests

from .exceptions import SharePointSyncError


class SharePointListGateway:
    """Wrapper mínimo para operações em listas SharePoint via Microsoft Graph."""

    GRAPH_BASE_URL = "https://graph.microsoft.com/v1.0"

    def __init__(
        self,
        site_id: str,
        list_id: str,
        access_token: str,
        session: Optional[requests.Session] = None,
    ) -> None:
        self.site_id = site_id
        self.list_id = list_id
        self.access_token = access_token
        self.session = session or requests.Session()

    def list_items(self, expand_fields: bool = True) -> list[dict]:
        expand = "?$expand=fields" if expand_fields else ""
        url = f"{self.GRAPH_BASE_URL}/sites/{self.site_id}/lists/{self.list_id}/items{expand}"
        response = self.session.get(url, headers=self._headers())
        self._raise_for_status(response)
        return response.json().get("value", [])

    def create_item(self, fields: dict) -> str:
        url = f"{self.GRAPH_BASE_URL}/sites/{self.site_id}/lists/{self.list_id}/items"
        response = self.session.post(
            url, headers=self._headers(), json={"fields": fields}
        )
        self._raise_for_status(response)
        payload = response.json()
        return payload["id"]

    def update_item(self, item_id: str, fields: dict) -> None:
        url = f"{self.GRAPH_BASE_URL}/sites/{self.site_id}/lists/{self.list_id}/items/{item_id}/fields"
        response = self.session.patch(url, headers=self._headers(), json=fields)
        self._raise_for_status(response)

    def delta(self, token: str | None = None) -> dict:
        """Obtém alterações incrementais usando o endpoint delta."""
        params = []
        if token:
            params.append(f"token={token}")
        params.append("$expand=fields")
        query = "&".join(params)
        url = (
            f"{self.GRAPH_BASE_URL}/sites/{self.site_id}/lists/{self.list_id}"
            f"/items/delta?{query}"
        )
        response = self.session.get(url, headers=self._headers())
        self._raise_for_status(response)
        return response.json()

    def item_versions(self, item_id: str, top: int = 2) -> list[dict]:
        """Retorna as últimas versões do item para comparação de antes/depois."""
        url = (
            f"{self.GRAPH_BASE_URL}/sites/{self.site_id}/lists/{self.list_id}"
            f"/items/{item_id}/versions?$top={top}"
        )
        response = self.session.get(url, headers=self._headers())
        self._raise_for_status(response)
        return response.json().get("value", [])

    def _headers(self) -> dict[str, str]:
        return {
            "Authorization": f"Bearer {self.access_token}",
            "Content-Type": "application/json",
        }

    @staticmethod
    def _raise_for_status(response: requests.Response) -> None:
        if response.ok:
            return
        raise SharePointSyncError(
            f"Falha na chamada ao Graph: {response.status_code} - {response.text}"
        )


__all__ = ["SharePointListGateway"]
