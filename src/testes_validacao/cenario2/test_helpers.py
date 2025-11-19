"""
Funções auxiliares e mocks para testes funcionais do Cenário 2.

Fornece:
- Criação de planilhas Excel de teste
- Mocks de SharePoint, Purview e Power BI
- Utilitários para validação de resultados
"""

from datetime import date, datetime
from pathlib import Path
from typing import List, Dict, Any, Optional
import hashlib
import json


# ============================================================================
# Criação de Dados de Teste
# ============================================================================

def criar_dados_projeto_valido(index: int = 1) -> Dict[str, Any]:
    """
    Cria dados de um projeto válido para testes.

    Args:
        index: Índice do projeto (usado para gerar IDs únicos)

    Returns:
        Dict com todos os campos obrigatórios preenchidos corretamente
    """
    # Níveis de risco aceitos pela validação (validation.py linha 118)
    niveis_risco = ['Baixo', 'Médio', 'Alto', 'Baixo']  # Removido 'Crítico' que não é aceito

    return {
        'project_id': f'PROJ-{index:03d}',
        'project_name': f'Projeto Teste {index}',
        'manager_email': f'gestor{index}@metro.sp.gov.br',
        'reporting_month': '2025-01',
        'physical_progress': min(70.0 + index, 100.0),
        'financial_progress': min(75.0 + index, 100.0),
        'risk_level': niveis_risco[index % 4],
        'notes': f'Observações do projeto {index}'
    }


def criar_lista_projetos_validos(quantidade: int = 10) -> List[Dict]:
    """Cria lista de projetos válidos para testes"""
    return [criar_dados_projeto_valido(i) for i in range(1, quantidade + 1)]


def criar_projeto_com_erro(tipo_erro: str, index: int = 1) -> Dict[str, Any]:
    """
    Cria dados de projeto com erro específico para teste de validação.

    Args:
        tipo_erro: Tipo de erro a injetar
            - 'project_id_vazio'
            - 'percentual_acima_100'
            - 'percentual_negativo'
            - 'email_invalido'
            - 'mes_invalido'
    """
    projeto = criar_dados_projeto_valido(index)

    if tipo_erro == 'project_id_vazio':
        projeto['project_id'] = ''
    elif tipo_erro == 'percentual_acima_100':
        projeto['physical_progress'] = 150.0
    elif tipo_erro == 'percentual_negativo':
        projeto['financial_progress'] = -10.0
    elif tipo_erro == 'email_invalido':
        projeto['manager_email'] = 'email_sem_arroba'
    elif tipo_erro == 'mes_invalido':
        projeto['reporting_month'] = 'invalido'
    elif tipo_erro == 'project_name_vazio':
        projeto['project_name'] = ''

    return projeto


# ============================================================================
# Mocks de Componentes Externos
# ============================================================================

class MockSharePointGateway:
    """
    Mock do SharePoint Gateway.

    Simula operações do SharePoint sem necessidade de tokens/credenciais reais.
    Armazena dados em memória para validação nos testes.
    """

    def __init__(self):
        self.items = {}
        self.next_id = 1
        self.operation_log = []

    def create_item(self, data: Dict) -> Dict:
        """Simula criação de item na lista do SharePoint"""
        item_id = f"SP-{self.next_id}"
        self.next_id += 1

        item = {
            'id': item_id,
            **data,
            'created_at': datetime.now().isoformat(),
            'modified_at': datetime.now().isoformat()
        }

        self.items[item_id] = item
        self.operation_log.append({
            'operation': 'create',
            'item_id': item_id,
            'timestamp': datetime.now()
        })

        return item

    def get_items(self) -> List[Dict]:
        """Retorna todos os itens da lista"""
        return list(self.items.values())

    def get_item(self, item_id: str) -> Optional[Dict]:
        """Retorna item específico"""
        return self.items.get(item_id)

    def update_item(self, item_id: str, updates: Dict) -> Dict:
        """Atualiza item existente"""
        if item_id not in self.items:
            raise ValueError(f"Item {item_id} não encontrado")

        self.items[item_id].update(updates)
        self.items[item_id]['modified_at'] = datetime.now().isoformat()

        self.operation_log.append({
            'operation': 'update',
            'item_id': item_id,
            'updates': updates,
            'timestamp': datetime.now()
        })

        return self.items[item_id]

    def find_by_identity_key(self, identity_key: str) -> Optional[Dict]:
        """Busca item pela chave de identidade (project_id::mes)"""
        for item in self.items.values():
            if item.get('identity_key') == identity_key:
                return item
        return None


class MockPurviewLogger:
    """
    Mock do Purview Audit Logger.

    Captura eventos de auditoria em memória para validação nos testes.
    """

    def __init__(self):
        self.events = []

    def log_event(self, event: Dict):
        """Registra evento de auditoria"""
        event_with_timestamp = {
            **event,
            'timestamp': datetime.now().isoformat(),
            'event_id': f"EVT-{len(self.events) + 1:05d}"
        }

        self.events.append(event_with_timestamp)
        return event_with_timestamp

    def get_events(self, event_type: Optional[str] = None) -> List[Dict]:
        """
        Retorna eventos registrados.

        Args:
            event_type: Filtrar por tipo de evento (opcional)
        """
        if event_type:
            return [e for e in self.events if e.get('event_type') == event_type]
        return self.events

    def get_latest_event(self) -> Optional[Dict]:
        """Retorna o evento mais recente"""
        return self.events[-1] if self.events else None

    def clear(self):
        """Limpa todos os eventos (útil para setUp de testes)"""
        self.events = []


class MockPowerBISnapshot:
    """
    Mock de snapshot do Power BI.

    Simula dados retornados do Power BI para comparação de indicadores.
    """

    def __init__(self, base_records: List[Dict]):
        """
        Cria snapshot baseado em registros fornecidos.

        Args:
            base_records: Registros que servirão de base para o snapshot
        """
        self.records = base_records
        self._snapshot = self._generate_snapshot()

    def _generate_snapshot(self) -> Dict[str, Any]:
        """Gera snapshot com indicadores calculados"""
        if not self.records:
            return {
                'total_projects': 0,
                'avg_physical_progress': 0.0,
                'avg_financial_progress': 0.0,
                'risk_distribution': {}
            }

        total = len(self.records)

        avg_physical = sum(r['physical_progress'] for r in self.records) / total
        avg_financial = sum(r['financial_progress'] for r in self.records) / total

        risk_dist = {}
        for record in self.records:
            risk = record['risk_level']
            risk_dist[risk] = risk_dist.get(risk, 0) + 1

        return {
            'total_projects': total,
            'avg_physical_progress': round(avg_physical, 2),
            'avg_financial_progress': round(avg_financial, 2),
            'risk_distribution': risk_dist,
            'generated_at': datetime.now().isoformat()
        }

    def get_snapshot(self) -> Dict[str, Any]:
        """Retorna o snapshot gerado"""
        return self._snapshot

    def introduce_drift(self, field: str, drift_percentage: float):
        """
        Introduz drift artificial em um indicador.

        Args:
            field: Campo a alterar (avg_physical_progress ou avg_financial_progress)
            drift_percentage: Percentual de drift a introduzir
        """
        if field in self._snapshot:
            original = self._snapshot[field]
            self._snapshot[field] = original * (1 + drift_percentage / 100)


# ============================================================================
# Funções de Validação
# ============================================================================

def validar_estrutura_resultado_pipeline(resultado: Dict) -> bool:
    """
    Valida que resultado do pipeline tem estrutura esperada.

    Campos obrigatórios:
    - registros_importados
    - registros_rejeitados
    - issues
    """
    campos_obrigatorios = [
        'registros_importados',
        'registros_rejeitados',
        'issues'
    ]

    for campo in campos_obrigatorios:
        if campo not in resultado:
            raise AssertionError(f"Campo obrigatório ausente: {campo}")

    return True


def calcular_checksum(dados: Dict) -> str:
    """
    Calcula checksum de um registro (deve ser idêntico ao método compute_checksum do modelo).

    Usado para validar detecção de alterações manuais.
    Segue exatamente a lógica de models.py linhas 82-96.
    """
    from datetime import date

    # Converte reporting_month para formato correto se necessário
    reporting_month = dados.get('reporting_month', '')
    if isinstance(reporting_month, date):
        reporting_month_str = reporting_month.strftime("%Y-%m-%d")
    else:
        reporting_month_str = str(reporting_month)

    canonical = "|".join([
        str(dados.get('project_id', '')),
        str(dados.get('project_name', '')),
        str(dados.get('manager_email', '')).lower(),
        reporting_month_str,
        f"{float(dados.get('physical_progress', 0)):.2f}",  # 2 casas decimais
        f"{float(dados.get('financial_progress', 0)):.2f}",  # 2 casas decimais
        str(dados.get('risk_level', '')).lower(),            # lowercase
        str(dados.get('notes', ''))                          # incluir notes
    ])

    return hashlib.sha256(canonical.encode('utf-8')).hexdigest()


def simular_alteracao_manual(registro: Dict, campo: str, novo_valor: Any) -> Dict:
    """
    Simula alteração manual de um campo sem atualizar checksum.

    Isso deve ser detectado pelo monitor de integridade.

    Args:
        registro: Registro original
        campo: Campo a alterar
        novo_valor: Novo valor do campo

    Returns:
        Registro alterado (com checksum desatualizado)
    """
    registro_alterado = registro.copy()
    registro_alterado[campo] = novo_valor
    # Mantém checksum original (não recalcula)
    # Isso simula edição manual no SharePoint

    return registro_alterado


def comparar_indicadores_com_tolerancia(
    valor_esperado: float,
    valor_obtido: float,
    tolerancia: float = 0.5
) -> bool:
    """
    Compara dois indicadores com tolerância de drift.

    Args:
        valor_esperado: Valor da planilha original
        valor_obtido: Valor do Power BI/SharePoint
        tolerancia: Tolerância de drift em percentual (padrão: 0.5%)

    Returns:
        True se diferença <= tolerância, False caso contrário
    """
    if valor_esperado == 0:
        return valor_obtido == 0

    diferenca_percentual = abs(
        (valor_obtido - valor_esperado) / valor_esperado * 100
    )

    return diferenca_percentual <= tolerancia


# ============================================================================
# Execução de Pipeline com Mocks
# ============================================================================

def executar_pipeline_mock(
    dados_projetos: List[Dict],
    mock_gateway: Optional[MockSharePointGateway] = None,
    mock_purview: Optional[MockPurviewLogger] = None
) -> Dict[str, Any]:
    """
    Executa pipeline completo usando mocks.

    Simula o fluxo:
    1. Ingestão de dados
    2. Validação
    3. Inserção no SharePoint
    4. Logging no Purview

    Args:
        dados_projetos: Lista de dicts com dados dos projetos
        mock_gateway: Mock do SharePoint (cria um novo se não fornecido)
        mock_purview: Mock do Purview (cria um novo se não fornecido)

    Returns:
        Dict com resultado da execução:
        - registros_importados
        - registros_rejeitados
        - issues
        - purview_events
        - sharepoint_items
    """
    from testes_validacao.cenario2.models import ProjectStatusRecord
    from testes_validacao.cenario2.validation import StatusDatasetValidator

    # Criar mocks se não fornecidos
    if mock_gateway is None:
        mock_gateway = MockSharePointGateway()
    if mock_purview is None:
        mock_purview = MockPurviewLogger()

    # Componentes
    validator = StatusDatasetValidator()

    # Criar todos os registros primeiro
    records = []
    for dados in dados_projetos:
        try:
            record = ProjectStatusRecord.from_raw(dados, source_file="test")
            records.append(record)
        except Exception as e:
            # Erro na criação do record (dados inválidos)
            rejected_count = rejected_count + 1 if 'rejected_count' in locals() else 1
            all_issues = all_issues + [{
                'severity': 'error',
                'field': 'general',
                'message': str(e),
                'record': dados.get('project_id', 'unknown')
            }] if 'all_issues' in locals() else [{
                'severity': 'error',
                'field': 'general',
                'message': str(e),
                'record': dados.get('project_id', 'unknown')
            }]

    # Validar todos os registros de uma vez
    validation_report = validator.validate(records) if records else None

    if validation_report:
        valid_records = validation_report.valid_records
        all_issues = validation_report.issues if not 'all_issues' in locals() else all_issues + list(validation_report.issues)
        rejected_count = len(records) - len(valid_records)
    else:
        valid_records = []
        all_issues = all_issues if 'all_issues' in locals() else []
        rejected_count = len(dados_projetos)

    # Processar registros válidos
    for record in valid_records:
        # Simular inserção no SharePoint
        item_data = {
            'project_id': record.project_id,
            'project_name': record.project_name,
            'manager_email': record.manager_email,
            'reporting_month': record.reporting_month.strftime('%Y-%m-%d'),
            'physical_progress': record.physical_progress,
            'financial_progress': record.financial_progress,
            'risk_level': record.risk_level,
            'notes': record.notes,
            'expected_checksum': record.expected_checksum,
            'status_flag': 'ok',
            'identity_key': record.identity_key
        }

        # Verificar duplicidade
        existing = mock_gateway.find_by_identity_key(record.identity_key)
        if existing:
            # Atualizar
            mock_gateway.update_item(existing['id'], item_data)
            operation = 'updated'
        else:
            # Criar novo
            mock_gateway.create_item(item_data)
            operation = 'created'

        # Log no Purview
        mock_purview.log_event({
            'event_type': 'record_processed',
            'operation': operation,
            'project_id': record.project_id,
            'reporting_month': record.reporting_month.strftime('%Y-%m'),
            'checksum': record.expected_checksum
        })

    return {
        'registros_importados': len(valid_records),
        'registros_rejeitados': rejected_count,
        'duplicados': 0,  # Tratado pelo find_by_identity_key
        'issues': [
            f"{i.get('field', 'unknown')}: {i.get('message', 'erro desconhecido')}"
            if isinstance(i, dict) else str(i)
            for i in all_issues
        ],
        'purview_events': mock_purview.get_events(),
        'sharepoint_items': mock_gateway.get_items(),
        'mocks': {
            'gateway': mock_gateway,
            'purview': mock_purview
        }
    }


def executar_monitor_integridade_mock(
    items_sharepoint: List[Dict],
    mock_purview: Optional[MockPurviewLogger] = None
) -> List[Dict]:
    """
    Executa monitor de integridade usando mocks.

    Detecta itens com checksum inválido (alterações manuais).

    Args:
        items_sharepoint: Items do SharePoint para verificar
        mock_purview: Mock do Purview para logging

    Returns:
        Lista de items com inconsistências detectadas
    """
    if mock_purview is None:
        mock_purview = MockPurviewLogger()

    inconsistencias = []

    for item in items_sharepoint:
        # Recalcular checksum usando TODOS os campos (incluindo notes)
        dados = {
            'project_id': item['project_id'],
            'project_name': item['project_name'],
            'manager_email': item['manager_email'],
            'reporting_month': item['reporting_month'],
            'physical_progress': item['physical_progress'],
            'financial_progress': item['financial_progress'],
            'risk_level': item['risk_level'],
            'notes': item.get('notes', '')  # IMPORTANTE: incluir notes!
        }

        checksum_atual = calcular_checksum(dados)
        checksum_esperado = item.get('expected_checksum', '')

        if checksum_atual != checksum_esperado:
            # Inconsistência detectada!
            item['status_flag'] = 'inconsistente'
            inconsistencias.append(item)

            # Log no Purview
            mock_purview.log_event({
                'event_type': 'integrity_violation',
                'project_id': item['project_id'],
                'checksum_expected': checksum_esperado,
                'checksum_actual': checksum_atual,
                'severity': 'high'
            })

    return inconsistencias
