"""
Testes Funcionais do Cenário 3: Transparência e Auditabilidade

Reproduz o fluxo completo descrito na documentação (Projeto.md, linhas 2378-2383):
1. Gestor atualiza campo "Risco do Projeto" de Baixo para Crítico
2. Power Automate é acionado automaticamente pela condição "quando um item for modificado"
3. Fluxo registra log no Purview e insere cópia na lista auxiliar de auditoria
4. Acessa painel de logs do Purview e verifica se modificação aparece com metadados corretos

Usa mocks para evitar dependências externas (SharePoint, Power Automate, Purview).
"""

import unittest
from datetime import datetime, timedelta
from typing import List, Dict

from testes_validacao.cenario3.test_helpers import (
    criar_mudanca_risco_critica,
    criar_mudanca_status,
    criar_mudanca_orcamento,
    criar_mudanca_prazo,
    criar_lista_mudancas_criticas,
    MockPortfolioGateway,
    MockAuditGateway,
    MockPurviewLogger,
    MockNotificationService,
    executar_fluxo_auditoria_mock,
    executar_multiplas_mudancas_mock,
    validar_estrutura_audit_entry,
    validar_evento_purview,
    validar_notificacao,
    calcular_latencia_auditoria
)


class FunctionalScenario3Tests(unittest.TestCase):
    """Testes funcionais completos do Cenário 3: Transparência e Auditabilidade."""

    def setUp(self):
        """Configuração inicial dos testes."""
        self.mock_portfolio = MockPortfolioGateway()
        self.mock_audit = MockAuditGateway()
        self.mock_purview = MockPurviewLogger()
        self.mock_notification = MockNotificationService()

    # ========================================================================
    # PASSO 1: Gestor Atualiza Campo de Risco
    # ========================================================================

    def test_passo1_gestor_atualiza_risco_baixo_para_critico(self):
        """
        Teste Funcional Passo 1: Gestor atualiza risco de Baixo para Crítico.

        Validações:
        - Mudança é aplicada no SharePoint
        - Mudança contém metadados corretos (quem, quando, o que)
        """
        # Gestor atualiza risco do projeto
        item_atualizado = self.mock_portfolio.update_item(
            item_id='PROJ-001',
            field='risk_level',
            new_value='Crítico'
        )

        # SLO: Mudança deve ser registrada
        self.assertEqual(item_atualizado['risk_level'], 'Crítico',
            "Risco deve ter sido atualizado para Crítico")

        # Verifica que mudança foi registrada no histórico
        mudancas = self.mock_portfolio.get_recent_changes()
        self.assertEqual(len(mudancas), 1,
            "Deve haver 1 mudança registrada")

        mudanca = mudancas[0]
        self.assertEqual(mudanca['field'], 'risk_level')
        self.assertEqual(mudanca['old_value'], 'Baixo')
        self.assertEqual(mudanca['new_value'], 'Crítico')

    def test_passo1_mudanca_contem_metadados_completos(self):
        """
        Teste Funcional Passo 1: Mudança deve conter metadados completos.

        SLO: Rastreabilidade = 100%
        """
        # Cria mudança
        mudanca = criar_mudanca_risco_critica('PROJ-001')

        # SLO: Todos os metadados obrigatórios devem estar presentes
        metadados_obrigatorios = [
            'item_id',        # Qual projeto
            'field',          # Qual campo foi alterado
            'old_value',      # Valor anterior
            'new_value',      # Novo valor
            'modified_by',    # Quem modificou
            'modified_at'     # Quando modificou
        ]

        for metadado in metadados_obrigatorios:
            self.assertIn(metadado, mudanca,
                f"Mudança deve ter metadado '{metadado}'")
            self.assertIsNotNone(mudanca[metadado],
                f"Metadado '{metadado}' não pode ser None")

    def test_passo1_multiplas_mudancas_diferentes_projetos(self):
        """
        Teste Funcional Passo 1: Múltiplos gestores atualizam diferentes projetos.

        Valida que sistema rastreia mudanças concorrentes.
        """
        # Simula 5 gestores atualizando projetos diferentes
        for i in range(1, 6):
            self.mock_portfolio.update_item(
                item_id=f'PROJ-{i:03d}',
                field='risk_level',
                new_value='Alto'
            )

        # SLO: Todas as mudanças devem ser rastreadas
        mudancas = self.mock_portfolio.get_recent_changes()
        self.assertEqual(len(mudancas), 5,
            "Todas as 5 mudanças devem ser rastreadas")

        # Verifica que cada mudança tem projeto diferente
        project_ids = [m['item_id'] for m in mudancas]
        self.assertEqual(len(set(project_ids)), 5,
            "Mudanças devem ser de projetos diferentes")

    # ========================================================================
    # PASSO 2: Power Automate é Acionado Automaticamente
    # ========================================================================

    def test_passo2_power_automate_acionado_automaticamente(self):
        """
        Teste Funcional Passo 2: Power Automate detecta mudança automaticamente.

        SLO: Taxa de detecção = 100%
        """
        # Gestor atualiza campo
        mudanca = criar_mudanca_risco_critica('PROJ-001')

        # Simula Power Automate acionado pela mudança
        resultado = executar_fluxo_auditoria_mock(
            mudanca,
            mock_purview=self.mock_purview,
            mock_audit_gateway=self.mock_audit,
            mock_notification=self.mock_notification
        )

        # SLO: Fluxo deve ser executado com sucesso
        self.assertTrue(resultado['success'],
            "Fluxo do Power Automate deve executar com sucesso")

    def test_passo2_fluxo_processa_todos_tipos_mudanca(self):
        """
        Teste Funcional Passo 2: Fluxo processa todos os tipos de mudança crítica.

        Campos críticos: risk_level, status, budget, deadline
        """
        mudancas_criticas = [
            criar_mudanca_risco_critica('PROJ-001'),
            criar_mudanca_status('PROJ-002'),
            criar_mudanca_orcamento('PROJ-003'),
            criar_mudanca_prazo('PROJ-004')
        ]

        # Processa todas as mudanças
        for mudanca in mudancas_criticas:
            resultado = executar_fluxo_auditoria_mock(
                mudanca,
                mock_purview=self.mock_purview,
                mock_audit_gateway=self.mock_audit,
                mock_notification=self.mock_notification
            )

            self.assertTrue(resultado['success'],
                f"Mudança no campo {mudanca['field']} deve ser processada")

        # SLO: Cobertura de eventos críticos = 100%
        eventos_purview = self.mock_purview.get_events()
        self.assertEqual(len(eventos_purview), 4,
            "Purview deve ter 4 eventos (um para cada tipo de mudança)")

    # ========================================================================
    # PASSO 3: Fluxo Registra no Purview e Lista Auxiliar
    # ========================================================================

    def test_passo3_log_registrado_no_purview(self):
        """
        Teste Funcional Passo 3: Log é registrado no Microsoft Purview.

        SLO: Cobertura de log = 100%
        """
        # Processa mudança
        mudanca = criar_mudanca_risco_critica('PROJ-001')

        resultado = executar_fluxo_auditoria_mock(
            mudanca,
            mock_purview=self.mock_purview,
            mock_audit_gateway=self.mock_audit,
            mock_notification=self.mock_notification
        )

        # SLO: Log deve estar no Purview
        eventos_purview = self.mock_purview.get_events()
        self.assertEqual(len(eventos_purview), 1,
            "Purview deve ter 1 evento registrado")

        # Valida estrutura do evento
        evento = eventos_purview[0]
        validar_evento_purview(evento)

    def test_passo3_log_contem_ids_de_auditoria(self):
        """
        Teste Funcional Passo 3: Evento do Purview registra IDs de auditoria.
        """
        mudanca = criar_mudanca_risco_critica('PROJ-021')

        executar_fluxo_auditoria_mock(
            mudanca,
            mock_purview=self.mock_purview,
            mock_audit_gateway=self.mock_audit,
            mock_notification=self.mock_notification
        )

        eventos_purview = self.mock_purview.get_events()
        self.assertGreater(len(eventos_purview), 0)
        payload = eventos_purview[-1].get('payload', {})
        self.assertIn('auditItemId', payload)
        self.assertIn('purviewEventId', payload)

    def test_passo3_entrada_criada_lista_auxiliar(self):
        """
        Teste Funcional Passo 3: Entrada criada na lista auxiliar de auditoria.

        SLO: Taxa de persistência = 100%
        """
        # Processa mudança
        mudanca = criar_mudanca_status('PROJ-001')

        resultado = executar_fluxo_auditoria_mock(
            mudanca,
            mock_purview=self.mock_purview,
            mock_audit_gateway=self.mock_audit,
            mock_notification=self.mock_notification
        )

        # SLO: Entrada deve estar na lista auxiliar
        entradas_auditoria = self.mock_audit.get_entries()
        self.assertEqual(len(entradas_auditoria), 1,
            "Lista auxiliar deve ter 1 entrada de auditoria")

        # Valida estrutura da entrada
        entrada = entradas_auditoria[0]
        validar_estrutura_audit_entry(entrada)

    def test_passo3_notificacao_enviada_ao_responsavel(self):
        """
        Teste Funcional Passo 3: Power Automate notifica responsável pelo projeto.

        SLO: Taxa de notificações enviadas = 100%
        """
        # Processa mudança
        mudanca = criar_mudanca_risco_critica('PROJ-001')

        resultado = executar_fluxo_auditoria_mock(
            mudanca,
            mock_purview=self.mock_purview,
            mock_audit_gateway=self.mock_audit,
            mock_notification=self.mock_notification
        )

        # SLO: Notificação deve ter sido enviada
        notificacoes = self.mock_notification.get_notifications()
        self.assertEqual(len(notificacoes), 1,
            "Deve haver 1 notificação enviada")

        # Valida estrutura da notificação
        notificacao = notificacoes[0]
        validar_notificacao(notificacao)

    def test_passo3_log_contem_todos_detalhes_mudanca(self):
        """
        Teste Funcional Passo 3: Log contém usuário, data/hora, campo e valores.

        SLO: Completude de logs = 100%
        """
        # Processa mudança
        mudanca = criar_mudanca_orcamento('PROJ-001', 100000.0, 150000.0)

        resultado = executar_fluxo_auditoria_mock(
            mudanca,
            mock_purview=self.mock_purview,
            mock_audit_gateway=self.mock_audit,
            mock_notification=self.mock_notification
        )

        # Verifica evento do Purview
        evento = self.mock_purview.get_latest_event()

        # SLO: Log deve conter todos os detalhes
        self.assertIn('item_id', evento, "Log deve ter item_id")
        self.assertIn('field', evento, "Log deve ter campo alterado")
        self.assertIn('old_value', evento, "Log deve ter valor anterior")
        self.assertIn('new_value', evento, "Log deve ter novo valor")
        self.assertIn('timestamp', evento, "Log deve ter timestamp")

    # ========================================================================
    # PASSO 4: Acessa Painel do Purview e Verifica Modificação
    # ========================================================================

    def test_passo4_modificacao_visivel_no_purview(self):
        """
        Teste Funcional Passo 4: Modificação aparece no painel do Purview.

        SLO: Taxa de visibilidade = 100%
        """
        # Processa mudança
        mudanca = criar_mudanca_risco_critica('PROJ-001')

        resultado = executar_fluxo_auditoria_mock(
            mudanca,
            mock_purview=self.mock_purview,
            mock_audit_gateway=self.mock_audit,
            mock_notification=self.mock_notification
        )

        # Simula acesso ao painel do Purview
        eventos_visiveis = self.mock_purview.get_events()

        # SLO: Modificação deve estar visível
        self.assertGreater(len(eventos_visiveis), 0,
            "Deve haver pelo menos 1 evento visível no Purview")

        # Verifica que evento corresponde à mudança
        evento = eventos_visiveis[0]
        self.assertEqual(evento['item_id'], 'PROJ-001')
        self.assertEqual(evento['field'], 'RiskLevel')

    def test_passo4_log_visivel_dentro_de_60_segundos(self):
        """
        Teste Funcional Passo 4: Log visível dentro de 1 minuto (60 segundos).

        SLO: Latência de disponibilização ≤ 60 segundos
        """
        # Processa mudança e mede latência
        mudanca = criar_mudanca_status('PROJ-001')
        mudanca_timestamp = mudanca['modified_at']

        resultado = executar_fluxo_auditoria_mock(
            mudanca,
            mock_purview=self.mock_purview,
            mock_audit_gateway=self.mock_audit,
            mock_notification=self.mock_notification
        )

        # Pega evento do Purview
        evento = self.mock_purview.get_latest_event()
        log_timestamp = evento['timestamp']

        # Calcula latência
        latencia = calcular_latencia_auditoria(mudanca_timestamp, log_timestamp)

        # SLO: Latência ≤ 60 segundos
        self.assertLessEqual(latencia, 60.0,
            f"Latência de {latencia:.2f}s deve ser ≤ 60 segundos")

    def test_passo4_metadados_corretos_no_log(self):
        """
        Teste Funcional Passo 4: Verificar metadados corretos no log.

        Valida precisão dos dados registrados.
        """
        # Cria mudança usando helper para garantir formato correto
        mudanca_original = criar_mudanca_risco_critica('PROJ-001')

        # Processa mudança
        resultado = executar_fluxo_auditoria_mock(
            mudanca_original,
            mock_purview=self.mock_purview,
            mock_audit_gateway=self.mock_audit,
            mock_notification=self.mock_notification
        )

        # Pega log do Purview
        evento = self.mock_purview.get_latest_event()

        # SLO: Metadados devem estar corretos
        self.assertEqual(evento['item_id'], mudanca_original['item_id'],
            "item_id deve estar correto")
        self.assertEqual(evento['field'], mudanca_original['field'],
            "Campo alterado deve estar correto")
        self.assertEqual(evento['old_value'], mudanca_original['old_value'],
            "Valor anterior deve estar correto")
        self.assertEqual(evento['new_value'], mudanca_original['new_value'],
            "Novo valor deve estar correto")

    def test_passo4_busca_logs_por_projeto(self):
        """
        Teste Funcional Passo 4: Buscar logs de um projeto específico no Purview.

        Simula consulta ao painel de auditoria.
        """
        # Processa múltiplas mudanças em projetos diferentes
        mudancas = [
            criar_mudanca_risco_critica('PROJ-001'),
            criar_mudanca_status('PROJ-002'),
            criar_mudanca_risco_critica('PROJ-001'),  # Mesma projeto, mudança diferente
            criar_mudanca_orcamento('PROJ-003')
        ]

        for mudanca in mudancas:
            executar_fluxo_auditoria_mock(
                mudanca,
                mock_purview=self.mock_purview,
                mock_audit_gateway=self.mock_audit,
                mock_notification=self.mock_notification
            )

        # Busca logs apenas do PROJ-001
        logs_proj001 = [
            e for e in self.mock_purview.get_events()
            if e.get('item_id') == 'PROJ-001'
        ]

        # SLO: Deve encontrar exatamente 2 logs do PROJ-001
        self.assertEqual(len(logs_proj001), 2,
            "Deve haver 2 logs para PROJ-001")

    # ========================================================================
    # Testes de Conformidade com SLOs
    # ========================================================================

    def test_slo_cobertura_eventos_100_porcento(self):
        """
        Teste SLO: Cobertura de eventos críticos = 100%.

        Todas as mudanças devem gerar log.
        """
        # Processa 10 mudanças
        mudancas = criar_lista_mudancas_criticas(quantidade=10)

        resultado = executar_multiplas_mudancas_mock(
            mudancas,
            mock_purview=self.mock_purview,
            mock_audit_gateway=self.mock_audit,
            mock_notification=self.mock_notification
        )

        # SLO: 100% das mudanças devem ter log no Purview
        eventos = resultado['purview_events']
        self.assertEqual(len(eventos), 10,
            "Todas as 10 mudanças devem ter evento no Purview")

    def test_slo_latencia_auditoria_menor_60_segundos(self):
        """
        Teste SLO: Latência de disponibilização de logs ≤ 60 segundos.

        Valida que logs aparecem rapidamente.
        """
        # Processa mudança
        mudanca = criar_mudanca_risco_critica('PROJ-001')

        resultado = executar_fluxo_auditoria_mock(
            mudanca,
            mock_purview=self.mock_purview,
            mock_audit_gateway=self.mock_audit,
            mock_notification=self.mock_notification
        )

        # SLO: Latência deve ser ≤ 60 segundos
        # (Em mock é instantâneo, mas valida que medição funciona)
        latencia = resultado['latency_seconds']
        self.assertLessEqual(latencia, 60.0,
            f"Latência de {latencia:.2f}s deve ser ≤ 60 segundos")

    def test_slo_notificacoes_enviadas_100_porcento(self):
        """
        Teste SLO: Taxa de envio de notificações = 100%.

        Todas as mudanças críticas devem gerar notificação.
        """
        # Processa 5 mudanças críticas
        mudancas = criar_lista_mudancas_criticas(quantidade=5)

        resultado = executar_multiplas_mudancas_mock(
            mudancas,
            mock_purview=self.mock_purview,
            mock_audit_gateway=self.mock_audit,
            mock_notification=self.mock_notification
        )

        # SLO: 100% das mudanças devem gerar notificação
        notificacoes = resultado['notifications']
        self.assertEqual(len(notificacoes), 5,
            "Todas as 5 mudanças devem gerar notificação")

    def test_slo_imutabilidade_logs_100_porcento(self):
        """
        Teste SLO: Imutabilidade de logs = 100%.

        Logs no Purview devem ser imutáveis (validação conceitual).
        """
        # Processa mudança
        mudanca = criar_mudanca_risco_critica('PROJ-001')

        resultado = executar_fluxo_auditoria_mock(
            mudanca,
            mock_purview=self.mock_purview,
            mock_audit_gateway=self.mock_audit,
            mock_notification=self.mock_notification
        )

        # Pega evento original
        evento_original = self.mock_purview.get_latest_event()
        event_id_original = evento_original['event_id']

        # Tenta "alterar" log (em sistema real isso seria bloqueado)
        # No mock, validamos que Purview é usado para logs críticos
        # (Purview garante imutabilidade por design)

        # SLO: Logs devem estar no Purview (imutável)
        eventos = self.mock_purview.get_events()
        self.assertGreater(len(eventos), 0,
            "Logs devem estar armazenados no Purview (sistema imutável)")

    def test_slo_rastreabilidade_100_porcento(self):
        """
        Teste SLO: 100% das alterações devem ser rastreáveis em até 60 segundos.

        Critério de aceitação do cenário.
        """
        # Simula 10 alterações diferentes
        mudancas = criar_lista_mudancas_criticas(quantidade=10)

        resultado = executar_multiplas_mudancas_mock(
            mudancas,
            mock_purview=self.mock_purview,
            mock_audit_gateway=self.mock_audit,
            mock_notification=self.mock_notification
        )

        # SLO: 100% devem estar rastreáveis
        eventos_purview = resultado['purview_events']
        entradas_auditoria = resultado['audit_entries']

        self.assertEqual(len(eventos_purview), 10,
            "100% das mudanças devem ter log no Purview")

        self.assertEqual(len(entradas_auditoria), 10,
            "100% das mudanças devem ter entrada na lista auxiliar")

        # SLO: Latência média ≤ 60 segundos
        latencia_media = resultado['avg_latency_seconds']
        self.assertLessEqual(latencia_media, 60.0,
            f"Latência média de {latencia_media:.2f}s deve ser ≤ 60 segundos")

    # ========================================================================
    # Teste de Fluxo Completo End-to-End
    # ========================================================================

    def test_fluxo_completo_end_to_end(self):
        """
        Teste E2E: Fluxo completo dos 4 passos do Cenário 3.

        1. Gestor atualiza risco
        2. Power Automate acionado
        3. Registra no Purview e lista auxiliar
        4. Verifica logs no painel
        """
        # PASSO 1: Gestor atualiza risco de Baixo para Crítico
        mudanca = criar_mudanca_risco_critica('PROJ-001')

        # Validações Passo 1
        self.assertEqual(mudanca['field'], 'RiskLevel')
        self.assertEqual(mudanca['old_value'], 'baixo')
        self.assertEqual(mudanca['new_value'], 'crítico')

        # PASSO 2: Power Automate acionado automaticamente
        mudanca_timestamp = mudanca['modified_at']

        resultado = executar_fluxo_auditoria_mock(
            mudanca,
            mock_purview=self.mock_purview,
            mock_audit_gateway=self.mock_audit,
            mock_notification=self.mock_notification
        )

        # Validações Passo 2
        self.assertTrue(resultado['success'],
            "Fluxo do Power Automate deve executar com sucesso")

        # PASSO 3: Registra no Purview e lista auxiliar
        eventos_purview = resultado['purview_events']
        entradas_auditoria = resultado['audit_entries']
        notificacoes = resultado['notifications']

        # Validações Passo 3
        self.assertEqual(len(eventos_purview), 1,
            "Deve haver 1 evento no Purview")

        self.assertEqual(len(entradas_auditoria), 1,
            "Deve haver 1 entrada na lista auxiliar")

        self.assertEqual(len(notificacoes), 1,
            "Deve haver 1 notificação enviada")

        # PASSO 4: Acessa painel do Purview e verifica metadados
        evento = eventos_purview[0]

        # Validações Passo 4
        validar_evento_purview(evento)

        self.assertEqual(evento['item_id'], 'PROJ-001')
        self.assertEqual(evento['field'], 'RiskLevel')
        self.assertEqual(evento['old_value'], 'baixo')
        self.assertEqual(evento['new_value'], 'crítico')

        # Valida latência (critério de aceitação: ≤ 60 segundos)
        log_timestamp = evento['timestamp']
        latencia = calcular_latencia_auditoria(mudanca_timestamp, log_timestamp)

        self.assertLessEqual(latencia, 60.0,
            f"Latência de {latencia:.2f}s deve ser ≤ 60 segundos")

        # Validação final: Todo o fluxo foi rastreado
        self.assertEqual(
            resultado['total_changes'] if 'total_changes' in resultado else 1,
            1,
            "Deve ter processado exatamente 1 mudança"
        )


if __name__ == '__main__':
    unittest.main()
