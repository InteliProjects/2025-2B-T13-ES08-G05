from __future__ import annotations

from dataclasses import dataclass, field
from datetime import date, datetime
from typing import Any, Mapping, Optional
import hashlib


def _normalize_str(value: Any) -> str:
    """Converte valores em string removendo espaços extras."""
    if value is None:
        return ""
    return str(value).strip()


def _parse_reporting_month(value: Any) -> date:
    """Aceita valores já no formato date ou converte strings comuns incluindo timezone."""
    if isinstance(value, date):
        return value
    text = _normalize_str(value)
    if not text:
        raise ValueError("O campo reporting_month é obrigatório.")
    # Remove sufixo de timezone para parsing simples
    if text.endswith("Z"):
        text = text[:-1]
    formats = ("%Y-%m-%d", "%Y/%m/%d", "%d/%m/%Y", "%Y-%m", "%Y-%m-%dT%H:%M:%S")
    for fmt in formats:
        try:
            dt = datetime.strptime(text, fmt)
            return date(dt.year, dt.month, dt.day)
        except ValueError:
            continue
    raise ValueError(f"Formato de data não suportado para reporting_month: {text}")


def _to_percentage(value: Any) -> float:
    """Normaliza percentual aceitando floats, ints ou textos '80%'."""
    if value is None:
        raise ValueError("Percentual obrigatório.")
    if isinstance(value, (int, float)):
        return float(value)
    text = _normalize_str(value).replace("%", "")
    return float(text)


@dataclass(frozen=True)
class ProjectStatusRecord:
    project_id: str
    project_name: str
    manager_email: str
    reporting_month: date
    physical_progress: float
    financial_progress: float
    risk_level: str
    notes: str = ""
    source_file: str = ""
    status_flag: str = "ok"
    sharepoint_id: Optional[str] = None
    expected_checksum: str = field(init=False)

    def __post_init__(self) -> None:
        object.__setattr__(self, "expected_checksum", self.compute_checksum())

    @classmethod
    def from_raw(cls, raw: Mapping[str, Any], source_file: str = "") -> "ProjectStatusRecord":
        """Cria o registro a partir do dicionário normalizado produzido na leitura do Excel."""
        return cls(
            project_id=_normalize_str(raw.get("project_id")),
            project_name=_normalize_str(raw.get("project_name")),
            manager_email=_normalize_str(raw.get("manager_email")),
            reporting_month=_parse_reporting_month(raw.get("reporting_month")),
            physical_progress=_to_percentage(raw.get("physical_progress")),
            financial_progress=_to_percentage(raw.get("financial_progress")),
            risk_level=_normalize_str(raw.get("risk_level")),
            notes=_normalize_str(raw.get("notes")),
            source_file=source_file,
        )

    @property
    def identity_key(self) -> str:
        """Chave composta usada para deduplicar (projeto + mês)."""
        month = self.reporting_month.strftime("%Y-%m-%d")
        return f"{self.project_id}::{month}"

    def compute_checksum(self) -> str:
        """Checksum SHA-256 usado para detecção de alterações manuais."""
        canonical = "|".join(
            [
                self.project_id,
                self.project_name,
                self.manager_email.lower(),
                self.reporting_month.strftime("%Y-%m-%d"),
                f"{self.physical_progress:.2f}",
                f"{self.financial_progress:.2f}",
                self.risk_level.lower(),
                self.notes,
            ]
        )
        return hashlib.sha256(canonical.encode("utf-8")).hexdigest()

    def to_sharepoint_payload(self) -> dict[str, Any]:
        """Transforma o registro no formato esperado pela lista do SharePoint."""
        return {
            "ProjectId": self.project_id,
            "ProjectName": self.project_name,
            "ManagerEmail": self.manager_email,
            "ReportingMonth": self.reporting_month.isoformat(),
            "PhysicalProgress": self.physical_progress,
            "FinancialProgress": self.financial_progress,
            "RiskLevel": self.risk_level,
            "Notes": self.notes,
            "StatusFlag": self.status_flag,
            "ExpectedChecksum": self.expected_checksum,
        }

    @staticmethod
    def checksum_from_sharepoint(fields: Mapping[str, Any]) -> str:
        """Permite recalcular o checksum a partir do conteúdo atual da lista."""
        canonical = "|".join(
            [
                _normalize_str(fields.get("ProjectId")),
                _normalize_str(fields.get("ProjectName")),
                _normalize_str(fields.get("ManagerEmail")).lower(),
                _normalize_str(fields.get("ReportingMonth")),
                f"{float(fields.get('PhysicalProgress', 0)):.2f}",
                f"{float(fields.get('FinancialProgress', 0)):.2f}",
                _normalize_str(fields.get("RiskLevel")).lower(),
                _normalize_str(fields.get("Notes")),
            ]
        )
        return hashlib.sha256(canonical.encode("utf-8")).hexdigest()


__all__ = ["ProjectStatusRecord"]
