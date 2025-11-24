from __future__ import annotations

from typing import Callable, Iterable, Optional
import time

import requests

from ..common.exceptions import NotificationDeliveryError


class NotificationService:
    """Envia notificações por e-mail para os responsáveis pelo projeto."""

    GRAPH_BASE_URL = "https://graph.microsoft.com/v1.0"

    def __init__(
        self,
        access_token: str,
        sender_user_id: str,
        session: Optional[requests.Session] = None,
        max_attempts: int = 3,
        backoff_seconds: float = 0.5,
        sleep_fn: Callable[[float], None] | None = None,
    ) -> None:
        self.access_token = access_token
        self.sender_user_id = sender_user_id
        self.session = session or requests.Session()
        self.max_attempts = max_attempts
        self.backoff_seconds = backoff_seconds
        self.sleep_fn = sleep_fn or time.sleep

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
        delay = self.backoff_seconds
        last_error = ""
        for attempt in range(1, self.max_attempts + 1):
            try:
                response = self.session.post(url, headers=self._headers(), json=payload)
                if response.status_code < 400:
                    return
                last_error = f"{response.status_code} - {response.text}"
            except Exception as exc:  # pragma: no cover - falhas inesperadas
                last_error = str(exc)
            if attempt == self.max_attempts:
                break
            self.sleep_fn(delay)
            delay *= 2
        raise NotificationDeliveryError(f"Falha ao enviar notificação após {self.max_attempts} tentativas: {last_error}")

    def _headers(self) -> dict[str, str]:
        return {
            "Authorization": f"Bearer {self.access_token}",
            "Content-Type": "application/json",
        }


__all__ = ["NotificationService"]
