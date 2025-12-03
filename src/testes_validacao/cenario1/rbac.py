from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Iterable, Set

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

    REPORT_CLEARANCE = {
        "RelatorioDiretoria": "diretoria",
        "PainelPMO": "operacional",
    }

    def __init__(
        self,
        directory: MockEntraDirectory,
        purview: MockPurviewClient,
        notifications: MockNotificationService,
        allowed_locations: Set[str] | None = None,
    ) -> None:
        self.directory = directory
        self.purview = purview
        self.notifications = notifications
        self.allowed_locations = allowed_locations or {"brasil", "sao_paulo", "sp"}

    def enforce(self, attempt: AccessAttempt) -> bool:
        if not self._passes_conditional_access(attempt):
            self._record_denial(attempt, reason="conditional_access")
            return False
        action = attempt.action
        if action == "modify_role":
            allowed = self._can_modify_role(attempt)
        elif action == "view_report":
            allowed = self._can_view_report(attempt)
        else:
            allowed = False
        if not allowed:
            self._record_denial(attempt, reason="rbac_abac")
        return allowed

    def _passes_conditional_access(self, attempt: AccessAttempt) -> bool:
        if not attempt.device_compliant:
            return False
        if attempt.location:
            location_normalized = attempt.location.replace("-", "_").lower()
            if location_normalized not in self.allowed_locations:
                return False
        return True

    def _can_modify_role(self, attempt: AccessAttempt) -> bool:
        required_roles = self.ROLE_MATRIX["modify_role"]
        user_roles = self.directory.user_roles(attempt.user_id)
        is_rbac_valid = bool(required_roles & user_roles)
        if not is_rbac_valid:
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
        hierarchy = {"operacional": 1, "confidencial": 2, "diretoria": 3}
        return hierarchy.get(user_clearance, 0) >= hierarchy.get(required_clearance, 0)

    def _record_denial(self, attempt: AccessAttempt, reason: str) -> None:
        event = {
            "user": attempt.user_id,
            "action": attempt.action,
            "resource": attempt.resource,
            "desiredRole": attempt.desired_role,
            "result": "blocked",
            "reason": reason,
            "deviceCompliant": attempt.device_compliant,
            "location": attempt.location,
            "timestamp": datetime.now(timezone.utc).isoformat(),
        }
        self.purview.log_event(event)
        subject = f"[Alerta Segurança] Bloqueio de {attempt.action}"
        body = (
            f"O usuário {attempt.user_id} teve a ação {attempt.action} "
            f"bloqueada no recurso {attempt.resource}."
        )
        recipients = attempt.tags.get("notify") or "governanca@pmo.gov.br"
        self.notifications.send_alert(subject, body, [recipients])


__all__ = ["AsIsAccessEvaluator", "EntraAccessEvaluator"]
