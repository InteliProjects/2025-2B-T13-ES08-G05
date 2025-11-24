from __future__ import annotations

from dataclasses import dataclass

from .mocks import (
    MockEntraDirectory,
    MockNotificationService,
    MockPurviewClient,
    MockSharePointFacade,
)
from .rbac import AsIsAccessEvaluator, EntraAccessEvaluator


@dataclass
class MockSecurityEnvironment:
    directory: MockEntraDirectory
    sharepoint: MockSharePointFacade
    purview: MockPurviewClient
    notifications: MockNotificationService
    as_is_engine: AsIsAccessEvaluator
    entra_engine: EntraAccessEvaluator

    def teardown(self) -> None:
        self.purview.reset()
        self.notifications.reset()


def build_environment() -> MockSecurityEnvironment:
    directory = MockEntraDirectory()
    sharepoint = MockSharePointFacade()
    purview = MockPurviewClient()
    notifications = MockNotificationService()
    as_is = AsIsAccessEvaluator(sharepoint)
    entra = EntraAccessEvaluator(directory, purview, notifications)

    # Seed de usuários e acessos
    sharepoint.grant_portfolio_access("ana.pmo")
    directory.assign_role("ana.pmo", "PMO")
    directory.assign_attribute("ana.pmo", "clearance", "operacional")

    directory.assign_role("sofia.dir", "Diretoria")
    directory.assign_attribute("sofia.dir", "clearance", "diretoria")

    directory.assign_role("carlos.gov", "AdminGovernanca")
    directory.assign_attribute("carlos.gov", "clearance", "diretoria")

    directory.assign_role("marina.gov", "AdminGovernanca")
    directory.assign_attribute("marina.gov", "clearance", "operacional")

    return MockSecurityEnvironment(
        directory=directory,
        sharepoint=sharepoint,
        purview=purview,
        notifications=notifications,
        as_is_engine=as_is,
        entra_engine=entra,
    )


__all__ = ["MockSecurityEnvironment", "build_environment"]
