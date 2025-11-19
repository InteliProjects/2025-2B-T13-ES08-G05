from __future__ import annotations

from typing import Iterable, Optional

import requests

from testes_validacao.common.exceptions import NotificationDeliveryError


class NotificationService:
    """Envia notificações por e-mail para os responsáveis pelo projeto."""

    GRAPH_BASE_URL = "https://graph.microsoft.com/v1.0"

    def __init__(
        self,
        access_token: str,
        sender_user_id: str,
        session: Optional[requests.Session] = None,
    ) -> None:
        self.access_token = access_token
        self.sender_user_id = sender_user_id
        self.session = session or requests.Session()

    def notify(self, recipients: Iterable[str], subject: str, body: str) -> None:
        to_recipients = [{"emailAddress": {"address": email}} for email in recipients if email]
        if not to_recipients:
            raise NotificationDeliveryError("Nenhum destinatário válido informado para a notificação.")
        url = f"{self.GRAPH_BASE_URL}/users/{self.sender_user_id}/sendMail"
        payload = {
            "message": {
                "subject": subject,
                "body": {
                    "contentType": "HTML",
                    "content": body,
                },
                "toRecipients": to_recipients,
            },
            "saveToSentItems": "false",
        }
        response = self.session.post(url, headers=self._headers(), json=payload)
        if response.status_code >= 400:
            raise NotificationDeliveryError(
                f"Falha ao enviar notificação: {response.status_code} - {response.text}"
            )

    def _headers(self) -> dict[str, str]:
        return {
            "Authorization": f"Bearer {self.access_token}",
            "Content-Type": "application/json",
        }


__all__ = ["NotificationService"]
