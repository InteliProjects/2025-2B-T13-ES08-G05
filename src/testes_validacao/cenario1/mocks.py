from __future__ import annotations

from collections import defaultdict
from typing import Dict, List, Set


class MockPurviewClient:
    """Simula o Microsoft Purview Compliance Center."""

    def __init__(self) -> None:
        self.events: List[dict] = []

    def log_event(self, event: dict) -> None:
        self.events.append(event)

    def reset(self) -> None:
        self.events.clear()


class MockNotificationService:
    """Simula o fluxo de alerta enviado pelo Power Automate."""

    def __init__(self) -> None:
        self.messages: List[dict] = []

    def send_alert(self, subject: str, body: str, recipients: List[str]) -> None:
        self.messages.append(
            {
                "subject": subject,
                "body": body,
                "recipients": recipients,
            }
        )

    def reset(self) -> None:
        self.messages.clear()


class MockSharePointFacade:
    """Replica o comportamento permissivo do ambiente AS IS."""

    def __init__(self) -> None:
        self.project_access: Dict[str, Set[str]] = defaultdict(set)

    def grant_portfolio_access(self, user_id: str, project: str = "portfolio") -> None:
        self.project_access[user_id].add(project)

    def has_any_access(self, user_id: str) -> bool:
        return bool(self.project_access.get(user_id))


class MockEntraDirectory:
    """Mantém as informações de RBAC e ABAC utilizadas na validação."""

    def __init__(self) -> None:
        self.roles: Dict[str, Set[str]] = defaultdict(set)
        self.attributes: Dict[str, Dict[str, str]] = defaultdict(dict)

    def assign_role(self, user_id: str, role: str) -> None:
        self.roles[user_id].add(role)

    def assign_attribute(self, user_id: str, name: str, value: str) -> None:
        self.attributes[user_id][name] = value

    def user_roles(self, user_id: str) -> Set[str]:
        return self.roles.get(user_id, set())

    def user_attribute(self, user_id: str, name: str) -> str | None:
        return self.attributes.get(user_id, {}).get(name)


__all__ = [
    "MockPurviewClient",
    "MockNotificationService",
    "MockSharePointFacade",
    "MockEntraDirectory",
]
