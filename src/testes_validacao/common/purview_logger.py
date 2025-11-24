from __future__ import annotations

import json
import logging
from datetime import datetime, timezone
from pathlib import Path
from typing import Protocol


class AuditSink(Protocol):
    def emit(self, payload: dict) -> None:  # pragma: no cover - interface
        ...


class FileAuditSink:
    """Fallback simples que registra os eventos em arquivo JSON lines."""

    def __init__(self, path: str | Path) -> None:
        self.path = Path(path)
        self.path.parent.mkdir(parents=True, exist_ok=True)

    def emit(self, payload: dict) -> None:
        with self.path.open("a", encoding="utf-8") as handler:
            handler.write(json.dumps(payload) + "\n")


class LoggingAuditSink:
    """Permite enviar os eventos para infraestrutura de observabilidade."""

    def __init__(self, logger_name: str = "purview.audit") -> None:
        self.logger = logging.getLogger(logger_name)

    def emit(self, payload: dict) -> None:
        self.logger.info("purview_event=%s", json.dumps(payload))


class PurviewAuditLogger:
    """Responsável por publicar os logs de inconsistência exigidos pela RNF."""

    def __init__(self, sink: AuditSink) -> None:
        self.sink = sink

    def log_event(
        self,
        reference_id: str,
        source: str,
        reason: str,
        payload: dict | None = None,
        event_type: str = "audit",
        severity: str = "info",
    ) -> None:
        event = {
            "referenceId": reference_id,
            "source": source,
            "reason": reason,
            "eventType": event_type,
            "severity": severity,
            "payload": payload or {},
            "timestamp": datetime.now(timezone.utc).isoformat(),
        }
        self.sink.emit(event)

    def log_inconsistency(
        self,
        reference_id: str,
        source: str,
        reason: str,
        payload: dict | None = None,
    ) -> None:
        self.log_event(
            reference_id=reference_id,
            source=source,
            reason=reason,
            payload=payload,
            event_type="inconsistency",
            severity="warning",
        )

    def log_remediation(
        self,
        reference_id: str,
        source: str,
        reason: str,
        payload: dict | None = None,
    ) -> None:
        self.log_event(
            reference_id=reference_id,
            source=source,
            reason=reason,
            payload=payload,
            event_type="remediation",
            severity="info",
        )


__all__ = ["AuditSink", "FileAuditSink", "LoggingAuditSink", "PurviewAuditLogger"]
