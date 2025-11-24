from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable

from .models import AccessAttempt
from .mocks import (
    MockEntraDirectory,
    MockNotificationService,
    MockPurviewClient,
    MockSharePointFacade,
)


@dataclass
class AsIsAccessEvaluator:
    """Reproduz a fragilidade do controle baseado apenas em listas."""

    sharepoint: MockSharePointFacade

    def enforce(self, attempt: AccessAttempt) -> bool:
        if attempt.action in {"modify_role", "view_report"}:
            return self.sharepoint.has_any_access(attempt.user_id)
        return True


class EntraAccessEvaluator:
    """Implementação RBAC + ABAC conforme os requisitos do cenário 1."""

    ROLE_MATRIX = {
        "modify_role": {"AdminGovernanca"},
        "view_report": {"Diretoria", "PMO"},
    }

    CLEARANCE_MATRIX = {"modify_role": "diretoria"}

    REPORT_CLEARANCE = {
        "RelatorioDiretoria": "diretoria",
        "PainelPMO": "operacional",
    }

    def __init__(
        self,
        directory: MockEntraDirectory,
        purview: MockPurviewClient,
        notifications: MockNotificationService,
    ) -> None:
        self.directory = directory
        self.purview = purview
        self.notifications = notifications

    def enforce(self, attempt: AccessAttempt) -> bool:
        action = attempt.action
        if action == "modify_role":
            allowed = self._can_modify_role(attempt)
        elif action == "view_report":
            allowed = self._can_view_report(attempt)
        else:
            allowed = False
        if not allowed:
            self._record_denial(attempt)
        else:
            self._record_allow(attempt)
        return allowed

    def _can_modify_role(self, attempt: AccessAttempt) -> bool:
        required_roles = self.ROLE_MATRIX["modify_role"]
        user_roles = self.directory.user_roles(attempt.user_id)
        is_rbac_valid = bool(required_roles & user_roles)
        if not is_rbac_valid:
            return False
        required_clearance = self.CLEARANCE_MATRIX["modify_role"]
        user_clearance = self.directory.user_attribute(attempt.user_id, "clearance") or ""
        if not self._has_clearance(user_clearance, required_clearance):
            return False
        target_role = attempt.desired_role or ""
        if target_role == "Diretoria" and "AdminGovernanca" not in user_roles:
            return False
        return True

    def _can_view_report(self, attempt: AccessAttempt) -> bool:
        resource = attempt.resource
        required_clearance = self.REPORT_CLEARANCE.get(resource)
        user_roles = self.directory.user_roles(attempt.user_id)
        allowed_roles = self.ROLE_MATRIX["view_report"]
        if "Diretoria" not in user_roles and resource == "RelatorioDiretoria":
            return False
        if not (allowed_roles & user_roles):
            return False
        if not required_clearance:
            return True
        user_clearance = self.directory.user_attribute(attempt.user_id, "clearance") or ""
        return self._has_clearance(user_clearance, required_clearance)

    @staticmethod
    def _has_clearance(user_clearance: str, required_clearance: str) -> bool:
        hierarchy = {"operacional": 1, "confidencial": 2, "diretoria": 3}
        return hierarchy.get(user_clearance, 0) >= hierarchy.get(required_clearance, 0)

    def _record_denial(self, attempt: AccessAttempt) -> None:
        event = {
            "user": attempt.user_id,
            "action": attempt.action,
            "resource": attempt.resource,
            "desiredRole": attempt.desired_role,
            "result": "blocked",
            "reason": "rbac_abac_denied",
            "roles": sorted(self.directory.user_roles(attempt.user_id)),
            "clearance": self.directory.user_attribute(attempt.user_id, "clearance"),
        }
        self.purview.log_event(event)
        subject = f"[Alerta Segurança] Bloqueio de {attempt.action}"
        body = (
            f"O usuário {attempt.user_id} teve a ação {attempt.action} "
            f"bloqueada no recurso {attempt.resource}."
        )
        recipients = attempt.tags.get("notify") or "governanca@pmo.gov.br"
        self.notifications.send_alert(subject, body, [recipients])

    def _record_allow(self, attempt: AccessAttempt) -> None:
        event = {
            "user": attempt.user_id,
            "action": attempt.action,
            "resource": attempt.resource,
            "desiredRole": attempt.desired_role,
            "result": "allowed",
            "reason": "rbac_abac_allowed",
            "roles": sorted(self.directory.user_roles(attempt.user_id)),
            "clearance": self.directory.user_attribute(attempt.user_id, "clearance"),
        }
        self.purview.log_event(event)


__all__ = ["AsIsAccessEvaluator", "EntraAccessEvaluator"]
