from __future__ import annotations

from pathlib import Path
from typing import Iterable, Mapping

from .models import ProjectStatusRecord

try:
    import pandas as pd
except ModuleNotFoundError: 
    pd = None


class ExcelStatusIngestor:
    """Responsável por ler a planilha enviada pelos gestores via Teams."""

    def __init__(self, column_mapping: Mapping[str, str]):
        """
        column_mapping: mapeia campos internos -> nomes das colunas no Excel.
        Ex: {"project_id": "ID Projeto"}
        """
        self.column_mapping = column_mapping

    def load(self, spreadsheet_path: str | Path) -> list[ProjectStatusRecord]:
        path = Path(spreadsheet_path)
        if pd is None:
            raise RuntimeError(
                "pandas não está instalado. Instale pandas e openpyxl para leitura do Excel."
            )
        df = pd.read_excel(path)
        missing = [col for col in self.column_mapping.values() if col not in df.columns]
        if missing:
            raise RuntimeError(f"Colunas ausentes na planilha: {missing}")
        dataset: list[ProjectStatusRecord] = []
        for row in df.to_dict(orient="records"):
            normalized = {
                internal: row[source]
                for internal, source in self.column_mapping.items()
            }
            dataset.append(ProjectStatusRecord.from_raw(normalized, source_file=path.name))
        return dataset


__all__ = ["ExcelStatusIngestor"]
