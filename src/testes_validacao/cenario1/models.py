from __future__ import annotations

from dataclasses import dataclass, field
from typing import Dict


@dataclass(frozen=True)
class AccessAttempt:
    """Representa uma ação que será avaliada pelos mecanismos de acesso."""

    user_id: str
    action: str
    resource: str
    desired_role: str | None = None
    device_compliant: bool = True
    location: str | None = None
    tags: Dict[str, str] = field(default_factory=dict)


__all__ = ["AccessAttempt"]
