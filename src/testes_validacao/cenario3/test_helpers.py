"""
Funções auxiliares e mocks para testes funcionais do Cenário 3.

Fornece:
- Criação de mudanças (changes) de teste
- Mocks de SharePoint Portfolio Gateway, Purview, e Notification Service
- Utilitários para validação de rastreabilidade
"""

from datetime import datetime
from typing import List, Dict, Any, Optional
import uuid


# ============================================================================
# Criação de Dados de Teste
# ============================================================================

def criar_mudanca_risco_critica(project_id: str = "PROJ-001") -> Dict[str, Any]:
    """
    Cria uma mudança crítica de risco (baixo → crítico).

    Args:
        project_id: ID do projeto

    Returns:
        Dict representando uma mudança de risco crítica

    Nota: O campo deve ser 'RiskLevel' (capitalizado) pois é assim que o SharePointChange
    processa em risk_transition (models.py linha 53).
    """
    return {
        'item_id': project_id,
        'field': 'RiskLevel',  # Capitalizado conforme esperado pelo modelo
        'old_value': 'baixo',   # Lowercase conforme _normalize().lower() no modelo
        'new_value': 'crítico',
        'modified_by': 'gestor@metro.sp.gov.br',
        'modified_at': datetime.now()
    }


def criar_mudanca_status(
    project_id: str = "PROJ-001",
    old_status: str = "Em Andamento",
    new_status: str = "Atrasado"
) -> Dict[str, Any]:
    """
    Cria uma mudança de status do projeto.

    Args:
        project_id: ID do projeto
        old_status: Status anterior
        new_status: Novo status

    Returns:
        Dict representando mudança de status
    """
    return {
        'item_id': project_id,
        'field': 'status',
        'old_value': old_status,
        'new_value': new_status,
        'modified_by': 'gestor@metro.sp.gov.br',
        'modified_at': datetime.now()
    }


def criar_mudanca_orcamento(
    project_id: str = "PROJ-001",
    old_budget: float = 100000.0,
    new_budget: float = 150000.0
) -> Dict[str, Any]:
    """
    Cria uma mudança de orçamento do projeto.

    Args:
        project_id: ID do projeto
        old_budget: Orçamento anterior
        new_budget: Novo orçamento

    Returns:
        Dict representando mudança de orçamento
    """
    return {
        'item_id': project_id,
        'field': 'budget',
        'old_value': str(old_budget),
        'new_value': str(new_budget),
        'modified_by': 'gestor@metro.sp.gov.br',
        'modified_at': datetime.now()
    }


def criar_mudanca_prazo(
    project_id: str = "PROJ-001",
    old_deadline: str = "2025-12-31",
    new_deadline: str = "2026-06-30"
) -> Dict[str, Any]:
    """
    Cria uma mudança de prazo do projeto.

    Args:
        project_id: ID do projeto
        old_deadline: Prazo anterior
        new_deadline: Novo prazo

    Returns:
        Dict representando mudança de prazo
    """
    return {
        'item_id': project_id,
        'field': 'deadline',
        'old_value': old_deadline,
        'new_value': new_deadline,
        'modified_by': 'gestor@metro.sp.gov.br',
        'modified_at': datetime.now()
    }


def criar_lista_mudancas_criticas(quantidade: int = 5) -> List[Dict]:
    """
    Cria lista de mudanças críticas de risco para testes em lote.

    Args:
        quantidade: Número de mudanças a criar

    Returns:
        Lista de mudanças de RiskLevel (único campo processado por RiskChangeFlow)

    Nota: RiskChangeFlow apenas processa mudanças de RiskLevel, então todas as
    mudanças criadas são deste tipo com diferentes transições.
    """
    mudancas = []
    transicoes_risco = [
        ('baixo', 'médio'),
        ('médio', 'alto'),
        ('baixo', 'alto'),
        ('alto', 'médio'),
        ('médio', 'baixo')
    ]

    for i in range(quantidade):
        old_value, new_value = transicoes_risco[i % len(transicoes_risco)]
        mudanca = {
            'item_id': f"PROJ-{i+1:03d}",
            'field': 'RiskLevel',
            'old_value': old_value,
            'new_value': new_value,
            'modified_by': 'gestor@metro.sp.gov.br',
            'modified_at': datetime.now()
        }
        mudancas.append(mudanca)

    return mudancas


# ============================================================================
# Mocks de Componentes Externos
# ============================================================================

class MockPortfolioGateway:
    """
    Mock do SharePoint Portfolio Gateway.

    Simula a lista de portfólio onde os gestores fazem alterações.
    """

    def __init__(self):
        self.portfolio_items = {}
        self.change_history = []

    def get_item(self, item_id: str) -> Optional[Dict]:
        """Retorna item do portfólio"""
        return self.portfolio_items.get(item_id)

    def update_item(self, item_id: str, field: str, new_value: Any) -> Dict:
        """
        Simula atualização de item no SharePoint.

        Dispara evento de mudança que será capturado pelo monitor.
        """
        if item_id not in self.portfolio_items:
            # Cria item se não existir
            self.portfolio_items[item_id] = {
                'id': item_id,
                'project_name': f'Projeto {item_id}',
                'risk_level': 'Baixo',
                'status': 'Em Andamento',
                'budget': 100000.0,
                'deadline': '2025-12-31'
            }

        old_value = self.portfolio_items[item_id].get(field)

        # Atualiza valor
        self.portfolio_items[item_id][field] = new_value
        self.portfolio_items[item_id]['modified_at'] = datetime.now().isoformat()

        # Registra mudança
        change = {
            'item_id': item_id,
            'field': field,
            'old_value': old_value,
            'new_value': new_value,
            'modified_by': 'gestor@metro.sp.gov.br',
            'modified_at': datetime.now()
        }

        self.change_history.append(change)

        return self.portfolio_items[item_id]

    def get_recent_changes(self, since: Optional[datetime] = None) -> List[Dict]:
        """
        Retorna mudanças recentes.

        Simula o webhook/polling que detecta alterações.
        """
        if since is None:
            return self.change_history

        return [
            c for c in self.change_history
            if c['modified_at'] >= since
        ]


class MockAuditGateway:
    """
    Mock do SharePoint Audit List Gateway.

    Simula a lista auxiliar de auditoria onde cópias das mudanças são armazenadas.
    """

    def __init__(self):
        self.audit_entries = {}
        self.next_id = 1

    def create_item(self, data: Dict) -> Dict:
        """Cria entrada de auditoria na lista auxiliar"""
        entry_id = f"AUD-{self.next_id:05d}"
        self.next_id += 1

        entry = {
            'id': entry_id,
            **data,
            'created_at': datetime.now().isoformat()
        }

        self.audit_entries[entry_id] = entry

        return entry

    def get_entries(self) -> List[Dict]:
        """Retorna todas as entradas de auditoria"""
        return list(self.audit_entries.values())

    def get_entry(self, entry_id: str) -> Optional[Dict]:
        """Retorna entrada específica"""
        return self.audit_entries.get(entry_id)

    def find_by_project(self, project_id: str) -> List[Dict]:
        """Busca entradas por projeto"""
        return [
            entry for entry in self.audit_entries.values()
            if entry.get('project_id') == project_id
        ]

    def find_by_field(self, field_name: str) -> List[Dict]:
        """Busca entradas por campo alterado"""
        return [
            entry for entry in self.audit_entries.values()
            if entry.get('field_changed') == field_name
        ]


class MockPurviewLogger:
    """
    Mock do Microsoft Purview Audit Logger.

    Captura eventos de auditoria em memória para validação.
    """

    def __init__(self):
        self.events = []

    def log_inconsistency(
        self,
        reference_id: str,
        source: str,
        reason: str,
        payload: Dict | None = None
    ):
        """Registra inconsistência no Purview (método compatível com PurviewAuditLogger real)"""
        payload = payload or {}

        # Cria evento com payload + campos flattened para facilitar testes
        event = {
            'referenceId': reference_id,
            'source': source,
            'reason': reason,
            'payload': payload,
            'timestamp': datetime.now().isoformat(),
            'event_id': str(uuid.uuid4()),
            # Campos flattened do payload para compatibilidade com testes
            'item_id': payload.get('referenceId', reference_id),
            'project_id': payload.get('projectId', ''),
            'field': payload.get('field', ''),
            'old_value': payload.get('previousValue', ''),
            'new_value': payload.get('currentValue', '')
        }

        self.events.append(event)
        return event

    def log_event(self, event: Dict):
        """Método legado para compatibilidade com testes antigos"""
        event_with_metadata = {
            **event,
            'timestamp': datetime.now().isoformat(),
            'event_id': str(uuid.uuid4()),
            'service': 'PMO-Portfolio-Audit'
        }

        self.events.append(event_with_metadata)
        return event_with_metadata

    def get_events(
        self,
        event_type: Optional[str] = None,
        since: Optional[datetime] = None
    ) -> List[Dict]:
        """
        Retorna eventos registrados com filtros opcionais.

        Args:
            event_type: Filtrar por tipo de evento
            since: Filtrar eventos desde data/hora
        """
        filtered = self.events

        if event_type:
            filtered = [e for e in filtered if e.get('event_type') == event_type]

        if since:
            filtered = [
                e for e in filtered
                if datetime.fromisoformat(e['timestamp']) >= since
            ]

        return filtered

    def get_latest_event(self) -> Optional[Dict]:
        """Retorna o evento mais recente"""
        return self.events[-1] if self.events else None

    def clear(self):
        """Limpa todos os eventos (útil para testes)"""
        self.events = []


class MockNotificationService:
    """
    Mock do serviço de notificações (Power Automate / Email).

    Simula envio de notificações para responsáveis.
    """

    def __init__(self):
        self.notifications_sent = []

    def notify(self, recipients: List[str], subject: str, body: str) -> None:
        """
        Método compatível com NotificationService real.

        Args:
            recipients: Lista de emails de destinatários
            subject: Assunto da notificação
            body: Corpo da notificação (HTML)
        """
        for recipient in recipients:
            notification = {
                'id': f"NOTIF-{len(self.notifications_sent) + 1:05d}",
                'recipient': recipient,
                'subject': subject,
                'body': body,
                'sent_at': datetime.now().isoformat(),
                'status': 'sent'
            }
            self.notifications_sent.append(notification)

    def send_change_notification(
        self,
        recipient: str,
        change: Dict,
        **kwargs
    ) -> Dict:
        """
        Método legado para compatibilidade com testes antigos.

        Args:
            recipient: Email do destinatário
            change: Dict com detalhes da mudança
            **kwargs: Dados adicionais da notificação

        Returns:
            Dict com confirmação do envio
        """
        notification = {
            'id': f"NOTIF-{len(self.notifications_sent) + 1:05d}",
            'recipient': recipient,
            'change': change,
            'sent_at': datetime.now().isoformat(),
            'status': 'sent',
            **kwargs
        }

        self.notifications_sent.append(notification)

        return notification

    def get_notifications(
        self,
        recipient: Optional[str] = None,
        project_id: Optional[str] = None
    ) -> List[Dict]:
        """
        Retorna notificações enviadas com filtros opcionais.

        Args:
            recipient: Filtrar por destinatário
            project_id: Filtrar por projeto
        """
        filtered = self.notifications_sent

        if recipient:
            filtered = [n for n in filtered if n.get('recipient') == recipient]

        if project_id:
            # Tenta buscar em diferentes estruturas
            filtered = [
                n for n in filtered
                if (n.get('change', {}).get('item_id') == project_id or
                    project_id in n.get('body', '') or
                    project_id in n.get('subject', ''))
            ]

        return filtered

    def clear(self):
        """Limpa notificações (útil para testes)"""
        self.notifications_sent = []


# ============================================================================
# Funções de Validação
# ============================================================================

def validar_estrutura_audit_entry(entry: Dict) -> bool:
    """
    Valida que entrada de auditoria tem estrutura esperada.

    Campos obrigatórios (flexíveis para diferentes formatos):
    - project_id ou ProjectId ou ReferenceId
    - field_changed ou FieldName ou field_name
    - old_value ou previous_value ou PreviousValue
    - new_value ou current_value ou CurrentValue
    - changed_by ou ChangedBy
    - changed_at ou ChangedAt

    Nota: Aceita tanto formato snake_case quanto PascalCase
    """
    if not entry:
        raise AssertionError("Entrada de auditoria não pode ser None")

    # Validações flexíveis para diferentes formatos de campo
    validations = [
        (['project_id', 'ProjectId', 'ReferenceId', 'reference_id'], "identificador do projeto"),
        (['field_changed', 'FieldName', 'field_name'], "campo alterado"),
        (['old_value', 'previous_value', 'PreviousValue'], "valor anterior"),
        (['new_value', 'current_value', 'CurrentValue'], "valor atual"),
        (['changed_by', 'ChangedBy'], "quem alterou"),
        (['changed_at', 'ChangedAt'], "quando alterou")
    ]

    for possible_keys, field_name in validations:
        if not any(key in entry for key in possible_keys):
            raise AssertionError(f"Campo obrigatório ausente: {field_name} (esperado: {possible_keys[0]})")

    return True


def validar_evento_purview(event: Dict) -> bool:
    """
    Valida que evento do Purview tem metadados esperados.

    Campos obrigatórios:
    - event_id
    - timestamp
    - referenceId ou item_id ou project_id (pelo menos um)

    Nota: Flexível para aceitar tanto eventos de log_event quanto log_inconsistency
    """
    if not event:
        raise AssertionError("Evento não pode ser None")

    if 'event_id' not in event:
        raise AssertionError("Evento deve ter event_id")

    if 'timestamp' not in event:
        raise AssertionError("Evento deve ter timestamp")

    # Deve ter pelo menos um identificador
    has_identifier = any(key in event for key in ['item_id', 'project_id', 'referenceId'])
    if not has_identifier:
        raise AssertionError("Evento deve ter item_id, project_id ou referenceId")

    return True


def validar_notificacao(notification: Dict) -> bool:
    """
    Valida que notificação tem campos esperados.

    Campos obrigatórios:
    - recipient
    - sent_at
    - subject ou body (pelo menos um com conteúdo)

    Nota: Flexível para aceitar notificações com ou sem campo 'change'
    """
    if not notification:
        raise AssertionError("Notificação não pode ser None")

    if 'recipient' not in notification:
        raise AssertionError("Notificação deve ter recipient")

    if 'sent_at' not in notification:
        raise AssertionError("Notificação deve ter sent_at")

    # Deve ter algum conteúdo (subject ou body)
    has_content = any(key in notification and notification[key] for key in ['subject', 'body', 'change'])
    if not has_content:
        raise AssertionError("Notificação deve ter subject, body ou change")

    return True


def calcular_latencia_auditoria(
    mudanca_timestamp: datetime,
    log_timestamp: datetime
) -> float:
    """
    Calcula latência entre mudança e log de auditoria (em segundos).

    Args:
        mudanca_timestamp: Quando a mudança ocorreu
        log_timestamp: Quando o log foi registrado

    Returns:
        Latência em segundos
    """
    # Se log_timestamp é string ISO, converte
    if isinstance(log_timestamp, str):
        log_timestamp = datetime.fromisoformat(log_timestamp)

    delta = log_timestamp - mudanca_timestamp
    return delta.total_seconds()


# ============================================================================
# Execução de Fluxo com Mocks
# ============================================================================

def executar_fluxo_auditoria_mock(
    mudanca: Dict,
    mock_purview: Optional[MockPurviewLogger] = None,
    mock_audit_gateway: Optional[MockAuditGateway] = None,
    mock_notification: Optional[MockNotificationService] = None
) -> Dict[str, Any]:
    """
    Executa fluxo completo de auditoria usando mocks.

    Simula o fluxo:
    1. Mudança detectada no SharePoint
    2. Log registrado no Purview
    3. Entrada criada na lista auxiliar de auditoria
    4. Notificação enviada ao responsável

    Args:
        mudanca: Dict com dados da mudança
        mock_purview: Mock do Purview (cria um novo se não fornecido)
        mock_audit_gateway: Mock da lista de auditoria
        mock_notification: Mock do serviço de notificações

    Returns:
        Dict com resultado da execução
    """
    from testes_validacao.cenario3.models import SharePointChange, AuditLogEntry
    from testes_validacao.cenario3.power_automate_flow import RiskChangeFlow
    from testes_validacao.cenario3.audit_repository import AuditListRepository

    # Criar mocks se não fornecidos
    if mock_purview is None:
        mock_purview = MockPurviewLogger()
    if mock_audit_gateway is None:
        mock_audit_gateway = MockAuditGateway()
    if mock_notification is None:
        mock_notification = MockNotificationService()

    # Cria repositório de auditoria
    audit_repo = AuditListRepository(mock_audit_gateway)

    # Cria fluxo de auditoria
    audit_flow = RiskChangeFlow(
        audit_repository=audit_repo,
        purview_logger=mock_purview,
        notification_service=mock_notification
    )

    # Converte mudança em SharePointChange usando estrutura correta do modelo
    # O modelo SharePointChange usa 'before' e 'after' dicts, não campos individuais
    field_changed = mudanca.get('field', 'RiskLevel')

    # Cria dicts 'before' e 'after' com o campo alterado
    before_dict = {field_changed: mudanca.get('old_value', '')}
    after_dict = {field_changed: mudanca.get('new_value', '')}

    change = SharePointChange(
        item_id=mudanca.get('item_id', ''),
        project_id=mudanca.get('item_id', ''),  # Usa item_id como project_id
        changed_by=mudanca.get('modified_by', 'gestor@metro.sp.gov.br'),
        changed_by_email=mudanca.get('modified_by', 'gestor@metro.sp.gov.br'),
        timestamp=mudanca.get('modified_at', datetime.now()),
        before=before_dict,
        after=after_dict
    )

    # Processa mudança através do fluxo (método correto é 'handle', não 'process_change')
    start_time = datetime.now()
    result = audit_flow.handle(change)
    end_time = datetime.now()

    # Calcula latência
    latency = (end_time - start_time).total_seconds()

    # Retorna resultado completo
    return {
        'success': result is not None,  # handle retorna None se não houver transição
        'latency_seconds': latency,
        'purview_events': mock_purview.get_events(),
        'audit_entries': mock_audit_gateway.get_entries(),
        'notifications': mock_notification.get_notifications(),
        'result': result,
        'mocks': {
            'purview': mock_purview,
            'audit_gateway': mock_audit_gateway,
            'notification': mock_notification
        }
    }


def executar_multiplas_mudancas_mock(
    mudancas: List[Dict],
    **kwargs
) -> Dict[str, Any]:
    """
    Executa múltiplas mudanças em lote.

    Args:
        mudancas: Lista de mudanças a processar
        **kwargs: Mocks a usar (reutilizados entre mudanças)

    Returns:
        Dict com estatísticas agregadas
    """
    # Extrai ou cria mocks (reutiliza entre mudanças)
    mock_purview = kwargs.get('mock_purview', MockPurviewLogger())
    mock_audit_gateway = kwargs.get('mock_audit_gateway', MockAuditGateway())
    mock_notification = kwargs.get('mock_notification', MockNotificationService())

    resultados = []
    total_latency = 0.0

    for mudanca in mudancas:
        resultado = executar_fluxo_auditoria_mock(
            mudanca,
            mock_purview=mock_purview,
            mock_audit_gateway=mock_audit_gateway,
            mock_notification=mock_notification
        )

        resultados.append(resultado)
        total_latency += resultado['latency_seconds']

    # Calcula estatísticas
    return {
        'total_changes': len(mudancas),
        'total_latency_seconds': total_latency,
        'avg_latency_seconds': total_latency / len(mudancas) if mudancas else 0,
        'purview_events': mock_purview.get_events(),
        'audit_entries': mock_audit_gateway.get_entries(),
        'notifications': mock_notification.get_notifications(),
        'mocks': {
            'purview': mock_purview,
            'audit_gateway': mock_audit_gateway,
            'notification': mock_notification
        }
    }
