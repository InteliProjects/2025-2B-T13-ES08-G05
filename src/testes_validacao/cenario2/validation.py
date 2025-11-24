from __future__ import annotations

from dataclasses import dataclass
from enum import Enum
import re
from typing import Iterable

from ..common.exceptions import ValidationError
from .models import ProjectStatusRecord


class Severity(str, Enum):
    ERROR = "error"
    WARNING = "warning"


@dataclass(frozen=True)
class ValidationIssue:
    code: str
    message: str
    severity: Severity
    field: str | None = None
    record_key: str | None = None


@dataclass
class ValidationReport:
    valid_records: list[ProjectStatusRecord]
    issues: list[ValidationIssue]

    @property
    def has_blocking_errors(self) -> bool:
        return any(issue.severity == Severity.ERROR for issue in self.issues)


class StatusDatasetValidator:
    """Executa as validações definidas no RNF de Confiabilidade."""

    def __init__(self) -> None:
        self.required_fields = {
            "project_id",
            "project_name",
            "manager_email",
            "reporting_month",
            "physical_progress",
            "financial_progress",
            "risk_level",
        }

    def validate(
        self,
        records: Iterable[ProjectStatusRecord],
        existing_identity_keys: set[str] | None = None,
    ) -> ValidationReport:
        issues: list[ValidationIssue] = []
        valid: list[ProjectStatusRecord] = []
        identity_index = set(existing_identity_keys or set())
        for record in records:
            record_issues = self._validate_record(record)
            duplicate_key = record.identity_key in identity_index
            if duplicate_key:
                record_issues.append(
                    ValidationIssue(
                        code="duplicate",
                        message="Registro duplicado para o mês informado.",
                        severity=Severity.ERROR,
                        record_key=record.identity_key,
                    )
                )
            if record_issues:
                issues.extend(record_issues)
                continue
            identity_index.add(record.identity_key)
            valid.append(record)
        return ValidationReport(valid_records=valid, issues=issues)

    def _validate_record(self, record: ProjectStatusRecord) -> list[ValidationIssue]:
        issues: list[ValidationIssue] = []
        missing = [
            field
            for field in self.required_fields
            if not getattr(record, field) and getattr(record, field) != 0
        ]
        for field in missing:
            issues.append(
                ValidationIssue(
                    code="missing_field",
                    message=f"O campo {field} é obrigatório.",
                    severity=Severity.ERROR,
                    field=field,
                    record_key=record.identity_key,
                )
            )
        email_pattern = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")
        if not record.manager_email or not email_pattern.match(record.manager_email):
            issues.append(
                ValidationIssue(
                    code="invalid_email",
                    message="E-mail do gestor inválido.",
                    severity=Severity.ERROR,
                    field="manager_email",
                    record_key=record.identity_key,
                )
            )
        if record.reporting_month.day != 1:
            issues.append(
                ValidationIssue(
                    code="invalid_reporting_month",
                    message="reporting_month deve usar o primeiro dia do mês (YYYY-MM-01).",
                    severity=Severity.ERROR,
                    field="reporting_month",
                    record_key=record.identity_key,
                )
            )
        range_checks = {
            "physical_progress": record.physical_progress,
            "financial_progress": record.financial_progress,
        }
        for field, value in range_checks.items():
            if value < 0 or value > 100:
                issues.append(
                    ValidationIssue(
                        code="percentage_out_of_bounds",
                        message=f"{field} deve estar entre 0 e 100.",
                        severity=Severity.ERROR,
                        field=field,
                        record_key=record.identity_key,
                    )
                )
        normalized_risk = record.risk_level.lower()
        if normalized_risk not in {"baixo", "médio", "medio", "alto", "critico", "crítico"}:
            issues.append(
                ValidationIssue(
                    code="invalid_risk_level",
                    message="risk_level deve ser baixo, médio, alto ou crítico.",
                    severity=Severity.ERROR,
                    field="risk_level",
                    record_key=record.identity_key,
                )
            )
        return issues


def ensure_valid(report: ValidationReport) -> list[ProjectStatusRecord]:
    if report.has_blocking_errors:
        formatted = "\n".join(
            f"[{issue.code}] {issue.message} (registro: {issue.record_key})"
            for issue in report.issues
        )
        raise ValidationError(f"Falha na validação dos dados:\n{formatted}")
    return report.valid_records


__all__ = [
    "Severity",
    "ValidationIssue",
    "ValidationReport",
    "StatusDatasetValidator",
    "ensure_valid",
]
