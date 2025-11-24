from __future__ import annotations

import unittest

from .environment import build_environment
from .models import AccessAttempt


class Scenario1SecurityTests(unittest.TestCase):
    """Testes TDD para o Cenário 1 - Segurança e Controle de Acesso."""

    def setUp(self) -> None:
        self.env = build_environment()

    def tearDown(self) -> None:
        self.env.teardown()

    def test_as_is_allows_privilege_escalation(self) -> None:
        """Reproduz o bug: SharePoint permite que PMO altere a própria permissão."""
        attempt = AccessAttempt(
            user_id="ana.pmo",
            action="modify_role",
            resource="ListaPortfólio",
            desired_role="Diretoria",
        )
        self.assertTrue(
            self.env.as_is_engine.enforce(attempt),
            "No ambiente atual a tentativa indevida deveria ser aceita, evidenciando a falha.",
        )

    def test_entra_blocks_privilege_escalation(self) -> None:
        attempt = AccessAttempt(
            user_id="ana.pmo",
            action="modify_role",
            resource="ListaPortfólio",
            desired_role="Diretoria",
            tags={"notify": "governanca@pmo.gov.br"},
        )
        allowed = self.env.entra_engine.enforce(attempt)
        self.assertFalse(allowed)
        self.assertEqual(self.env.purview.events[-1]["action"], "modify_role")
        self.assertEqual(self.env.purview.events[-1]["result"], "blocked")

    def test_entra_blocks_director_report(self) -> None:
        attempt = AccessAttempt(
            user_id="ana.pmo",
            action="view_report",
            resource="RelatorioDiretoria",
        )
        allowed = self.env.entra_engine.enforce(attempt)
        self.assertFalse(allowed)
        self.assertIn("RelatorioDiretoria", self.env.purview.events[-1]["resource"])

    def test_director_can_view_report(self) -> None:
        attempt = AccessAttempt(
            user_id="sofia.dir",
            action="view_report",
            resource="RelatorioDiretoria",
        )
        self.assertTrue(self.env.entra_engine.enforce(attempt))

    def test_modify_role_requires_clearance(self) -> None:
        attempt = AccessAttempt(
            user_id="marina.gov",
            action="modify_role",
            resource="ListaPortfólio",
            desired_role="Diretoria",
        )
        allowed = self.env.entra_engine.enforce(attempt)
        self.assertFalse(allowed)
        self.assertEqual(self.env.purview.events[-1]["result"], "blocked")
        self.assertEqual(self.env.purview.events[-1]["reason"], "rbac_abac_denied")

    def test_admin_governanca_logs_allow(self) -> None:
        attempt = AccessAttempt(
            user_id="carlos.gov",
            action="modify_role",
            resource="ListaPortfólio",
            desired_role="Diretoria",
        )
        allowed = self.env.entra_engine.enforce(attempt)
        self.assertTrue(allowed)
        self.assertEqual(self.env.purview.events[-1]["result"], "allowed")
        self.assertEqual(self.env.purview.events[-1]["reason"], "rbac_abac_allowed")

    def test_notification_sent_on_denial(self) -> None:
        attempt = AccessAttempt(
            user_id="ana.pmo",
            action="view_report",
            resource="RelatorioDiretoria",
            tags={"notify": "alertas@pmo.gov.br"},
        )
        self.env.entra_engine.enforce(attempt)
        message = self.env.notifications.messages[-1]
        self.assertEqual(message["recipients"], ["alertas@pmo.gov.br"])
        self.assertIn("bloqueada", message["body"].lower())


if __name__ == "__main__":  # pragma: no cover
    unittest.main()
