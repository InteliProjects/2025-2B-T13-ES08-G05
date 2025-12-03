"""
Testes Funcionais do Cenário 2: Integridade de Dados

Reproduz o fluxo completo descrito na documentação (Projeto.md, linhas 2355-2360):
1. Gestor envia planilha Excel com dados de status de projetos
2. Script valida e insere dados no SharePoint (rejeitando inválidos)
3. Compara indicadores do Power BI com planilha original
4. Simula erro manual e detecta inconsistência

Usa mocks para evitar dependências externas (SharePoint, Power BI, Purview).
"""

import unittest
from datetime import date
from typing import List, Dict

from testes_validacao.common.exceptions import IndicatorDriftError
from testes_validacao.cenario2.indicator_comparator import PowerBIIndicatorComparator
from testes_validacao.cenario2.models import ProjectStatusRecord
from testes_validacao.cenario2.test_helpers import (
    criar_dados_projeto_valido,
    criar_lista_projetos_validos,
    criar_projeto_com_erro,
    MockSharePointGateway,
    MockPurviewLogger,
    MockPowerBISnapshot,
    executar_pipeline_mock,
    executar_monitor_integridade_mock,
    validar_estrutura_resultado_pipeline,
    simular_alteracao_manual,
    comparar_indicadores_com_tolerancia
)


class FunctionalScenario2Tests(unittest.TestCase):
    """Testes funcionais completos do Cenário 2: Integridade de Dados."""

    def setUp(self):
        """Configuração inicial dos testes."""
        self.mock_gateway = MockSharePointGateway()
        self.mock_purview = MockPurviewLogger()

    # ========================================================================
    # PASSO 1: Gestor Envia Planilha Excel
    # ========================================================================

    def test_passo1_gestor_envia_planilha_valida(self):
        """
        Teste Funcional Passo 1: Gestor envia planilha Excel com dados válidos.

        Validações:
        - Planilha contém todos os campos obrigatórios
        - Dados estão no formato correto
        - Pronto para processamento
        """
        # Simula planilha Excel com 10 projetos válidos
        dados_planilha = criar_lista_projetos_validos(quantidade=10)

        # SLO: 100% dos campos obrigatórios devem estar presentes
        campos_obrigatorios = [
            'project_id', 'project_name', 'manager_email',
            'reporting_month', 'physical_progress',
            'financial_progress', 'risk_level'
        ]

        for i, projeto in enumerate(dados_planilha):
            for campo in campos_obrigatorios:
                self.assertIn(campo, projeto,
                    f"Projeto {i+1} deve ter campo obrigatório '{campo}'")

        # Validação: Todos os projetos devem ter IDs únicos
        project_ids = [p['project_id'] for p in dados_planilha]
        self.assertEqual(len(project_ids), len(set(project_ids)),
            "Planilha não deve ter project_ids duplicados")

    def test_passo1_planilha_com_dados_invalidos(self):
        """
        Teste Funcional Passo 1: Gestor envia planilha com dados inválidos.

        Simula cenário onde planilha contém erros de preenchimento.
        """
        # Cria planilha com mix de dados válidos e inválidos
        dados_planilha = [
            criar_dados_projeto_valido(1),
            criar_dados_projeto_valido(2),
            criar_projeto_com_erro('project_id_vazio', 3),
            criar_projeto_com_erro('percentual_acima_100', 4),
            criar_dados_projeto_valido(5),
            criar_projeto_com_erro('email_invalido', 6),
        ]

        # Total: 6 projetos (3 válidos, 3 inválidos)
        self.assertEqual(len(dados_planilha), 6)

        # Projetos inválidos devem ter os erros esperados
        self.assertEqual(dados_planilha[2]['project_id'], '')
        self.assertGreater(dados_planilha[3]['physical_progress'], 100)
        self.assertNotIn('@', dados_planilha[5]['manager_email'])

    # ========================================================================
    # PASSO 2: Script Valida e Insere no SharePoint
    # ========================================================================

    def test_passo2_pipeline_processa_dados_validos(self):
        """
        Teste Funcional Passo 2: Pipeline valida e insere dados válidos no SharePoint.

        Validações:
        - Dados válidos são aceitos
        - Inserção no SharePoint ocorre corretamente
        - Logs de auditoria são gerados
        """
        # Planilha com 10 projetos válidos
        dados_planilha = criar_lista_projetos_validos(quantidade=10)

        # Executa pipeline completo
        resultado = executar_pipeline_mock(
            dados_planilha,
            mock_gateway=self.mock_gateway,
            mock_purview=self.mock_purview
        )

        # SLO: Taxa de aceitação de dados válidos = 100%
        self.assertEqual(resultado['registros_importados'], 10,
            "Todos os 10 registros válidos devem ser importados")

        self.assertEqual(resultado['registros_rejeitados'], 0,
            "Nenhum registro válido deve ser rejeitado")

        # Validação: Itens devem estar no SharePoint
        items_sharepoint = self.mock_gateway.get_items()
        self.assertEqual(len(items_sharepoint), 10,
            "SharePoint deve ter 10 itens inseridos")

        # SLO: Cobertura de auditoria = 100%
        eventos_purview = self.mock_purview.get_events()
        self.assertEqual(len(eventos_purview), 10,
            "Purview deve ter 10 eventos de auditoria")

    def test_passo2_pipeline_rejeita_dados_invalidos(self):
        """
        Teste Funcional Passo 2: Pipeline rejeita dados inválidos.

        SLO: Taxa de rejeição de dados inválidos = 100%
        """
        # Planilha com mix: 7 válidos + 3 inválidos
        dados_planilha = criar_lista_projetos_validos(quantidade=7) + [
            criar_projeto_com_erro('project_id_vazio', 8),
            criar_projeto_com_erro('percentual_negativo', 9),
            criar_projeto_com_erro('email_invalido', 10),
        ]

        # Executa pipeline
        resultado = executar_pipeline_mock(
            dados_planilha,
            mock_gateway=self.mock_gateway,
            mock_purview=self.mock_purview
        )

        # SLO: Dados inválidos devem ser rejeitados
        self.assertEqual(resultado['registros_importados'], 7,
            "Apenas 7 registros válidos devem ser importados")

        self.assertEqual(resultado['registros_rejeitados'], 3,
            "3 registros inválidos devem ser rejeitados")

        # Validação: Issues devem ser reportados
        self.assertGreater(len(resultado['issues']), 0,
            "Deve haver issues reportados para dados inválidos")

        # SLO: Dados inválidos não devem poluir o SharePoint
        items_sharepoint = self.mock_gateway.get_items()
        self.assertEqual(len(items_sharepoint), 7,
            "SharePoint deve ter APENAS os 7 registros válidos")

    def test_passo2_pipeline_detecta_duplicatas(self):
        """
        Teste Funcional Passo 2: Pipeline detecta e trata duplicatas.

        SLO: Duplicidades publicadas = 0
        """
        # Cria projeto base
        projeto_original = criar_dados_projeto_valido(1)

        # Primeira importação
        resultado1 = executar_pipeline_mock(
            [projeto_original],
            mock_gateway=self.mock_gateway,
            mock_purview=self.mock_purview
        )

        self.assertEqual(resultado1['registros_importados'], 1)

        # Segunda importação do MESMO projeto (mesma identity_key)
        projeto_duplicado = criar_dados_projeto_valido(1)
        # Altera algum dado para simular atualização
        projeto_duplicado['physical_progress'] = 85.0

        resultado2 = executar_pipeline_mock(
            [projeto_duplicado],
            mock_gateway=self.mock_gateway,
            mock_purview=self.mock_purview
        )

        # SLO: Duplicata deve ser tratada (atualização, não criação)
        items_sharepoint = self.mock_gateway.get_items()
        self.assertEqual(len(items_sharepoint), 1,
            "SharePoint deve ter apenas 1 item (atualizado, não duplicado)")

        # Verifica que o valor foi atualizado
        item = items_sharepoint[0]
        self.assertEqual(item['physical_progress'], 85.0,
            "Valor deve ter sido atualizado para 85.0")

    def test_passo2_validacao_tipos_e_ranges(self):
        """
        Teste Funcional Passo 2: Validação de tipos e ranges de dados.

        SLO: Taxa de inconsistência ≤ 1%
        """
        # Testa múltiplos tipos de erros de validação
        erros_testados = [
            criar_projeto_com_erro('percentual_acima_100', 1),
            criar_projeto_com_erro('percentual_negativo', 2),
            criar_projeto_com_erro('email_invalido', 3),
            criar_projeto_com_erro('mes_invalido', 4),
            criar_projeto_com_erro('project_name_vazio', 5),
        ]

        for projeto_invalido in erros_testados:
            # Reseta mocks
            self.mock_gateway = MockSharePointGateway()
            self.mock_purview = MockPurviewLogger()

            resultado = executar_pipeline_mock(
                [projeto_invalido],
                mock_gateway=self.mock_gateway,
                mock_purview=self.mock_purview
            )

            # SLO: Todos os erros devem ser detectados
            self.assertEqual(resultado['registros_rejeitados'], 1,
                f"Erro {projeto_invalido} deve ser rejeitado")

    # ========================================================================
    # PASSO 3: Comparação Power BI vs Planilha Original
    # ========================================================================

    def test_passo3_indicadores_sem_drift(self):
        """
        Teste Funcional Passo 3: Comparação de indicadores sem drift.

        SLO: Tolerância de drift = 0.5%
        """
        # Cria 10 projetos e importa
        dados_planilha = criar_lista_projetos_validos(quantidade=10)

        resultado = executar_pipeline_mock(
            dados_planilha,
            mock_gateway=self.mock_gateway,
            mock_purview=self.mock_purview
        )

        # Cria snapshot do Power BI baseado nos mesmos dados
        items_sharepoint = self.mock_gateway.get_items()

        # Converte items do SharePoint para formato esperado
        records_for_snapshot = []
        for item in items_sharepoint:
            records_for_snapshot.append({
                'physical_progress': item['physical_progress'],
                'financial_progress': item['financial_progress'],
                'risk_level': item['risk_level']
            })

        powerbi_snapshot = MockPowerBISnapshot(records_for_snapshot)
        snapshot = powerbi_snapshot.get_snapshot()

        # Calcula médias da planilha original
        avg_physical_planilha = sum(p['physical_progress'] for p in dados_planilha) / len(dados_planilha)
        avg_financial_planilha = sum(p['financial_progress'] for p in dados_planilha) / len(dados_planilha)

        # SLO: Indicadores devem estar idênticos (drift = 0%)
        self.assertTrue(
            comparar_indicadores_com_tolerancia(
                avg_physical_planilha,
                snapshot['avg_physical_progress'],
                tolerancia=0.5
            ),
            "Progresso físico médio deve estar dentro da tolerância"
        )

        self.assertTrue(
            comparar_indicadores_com_tolerancia(
                avg_financial_planilha,
                snapshot['avg_financial_progress'],
                tolerancia=0.5
            ),
            "Progresso financeiro médio deve estar dentro da tolerância"
        )

    def test_passo3_deteccao_drift_acima_tolerancia(self):
        """
        Teste Funcional Passo 3: Detecção de drift acima da tolerância.

        SLO: Drift > 0.5% deve ser detectado e alertado
        """
        # Cria e importa projetos
        dados_planilha = criar_lista_projetos_validos(quantidade=10)

        resultado = executar_pipeline_mock(
            dados_planilha,
            mock_gateway=self.mock_gateway,
            mock_purview=self.mock_purview
        )

        # Cria snapshot do Power BI
        items_sharepoint = self.mock_gateway.get_items()
        records_for_snapshot = []
        for item in items_sharepoint:
            records_for_snapshot.append({
                'physical_progress': item['physical_progress'],
                'financial_progress': item['financial_progress'],
                'risk_level': item['risk_level']
            })

        powerbi_snapshot = MockPowerBISnapshot(records_for_snapshot)

        # Introduz drift artificial de 2% (acima da tolerância de 0.5%)
        powerbi_snapshot.introduce_drift('avg_physical_progress', 2.0)

        snapshot = powerbi_snapshot.get_snapshot()

        # Calcula média da planilha original
        avg_physical_planilha = sum(p['physical_progress'] for p in dados_planilha) / len(dados_planilha)

        # SLO: Drift de 2% deve ser REJEITADO (acima de 0.5%)
        drift_detectado = not comparar_indicadores_com_tolerancia(
            avg_physical_planilha,
            snapshot['avg_physical_progress'],
            tolerancia=0.5
        )

        self.assertTrue(drift_detectado,
            "Drift de 2% deve ser detectado como acima da tolerância de 0.5%")

    def test_passo3_drift_no_limite_tolerancia(self):
        """
        Teste Funcional Passo 3: Drift exatamente no limite da tolerância (0.5%).

        SLO: Drift = 0.5% deve ser aceito (inclusivo)
        """
        # Valores com drift exato de 0.5%
        valor_planilha = 100.0
        valor_powerbi = 100.5  # Exatamente 0.5% de diferença

        # SLO: Deve ser aceito
        aceito = comparar_indicadores_com_tolerancia(
            valor_planilha,
            valor_powerbi,
            tolerancia=0.5
        )

        self.assertTrue(aceito,
            "Drift de exatamente 0.5% deve ser aceito (limite inclusivo)")

    def test_passo3_drift_percentual_relativo(self):
        """
        Teste Funcional Passo 3: Detecta drift percentual quando habilitado.
        """
        # Constrói registros base
        registros = [
            ProjectStatusRecord.from_raw({
                'project_id': 'PROJ-001',
                'project_name': 'Projeto 1',
                'manager_email': 'gestor1@metro.sp.gov.br',
                'reporting_month': '2025-01-01',
                'physical_progress': 80.0,
                'financial_progress': 82.0,
                'risk_level': 'Baixo',
            }),
            ProjectStatusRecord.from_raw({
                'project_id': 'PROJ-002',
                'project_name': 'Projeto 2',
                'manager_email': 'gestor2@metro.sp.gov.br',
                'reporting_month': '2025-01-01',
                'physical_progress': 70.0,
                'financial_progress': 68.0,
                'risk_level': 'Médio',
            }),
        ]
        # Snapshot do SharePoint com drift de +1% em progresso físico
        snapshot = []
        for rec in registros:
            snapshot.append({
                "fields": {
                    "ProjectId": rec.project_id,
                    "ProjectName": rec.project_name,
                    "ManagerEmail": rec.manager_email,
                    "ReportingMonth": rec.reporting_month.isoformat(),
                    "PhysicalProgress": rec.physical_progress * 1.01,
                    "FinancialProgress": rec.financial_progress,
                    "RiskLevel": rec.risk_level,
                    "Notes": rec.notes,
                }
            })
        comparator = PowerBIIndicatorComparator(tolerance=0.5, use_relative=True)
        with self.assertRaises(IndicatorDriftError):
            comparator.compare(registros, snapshot)

    # ========================================================================
    # PASSO 4: Simulação de Erro Manual e Detecção
    # ========================================================================

    def test_passo4_deteccao_alteracao_manual(self):
        """
        Teste Funcional Passo 4: Detecção de alteração manual no SharePoint.

        SLO: 100% das alterações manuais devem ser detectadas
        """
        # Importa projeto válido
        dados_planilha = [criar_dados_projeto_valido(1)]

        resultado = executar_pipeline_mock(
            dados_planilha,
            mock_gateway=self.mock_gateway,
            mock_purview=self.mock_purview
        )

        # Pega item do SharePoint
        items = self.mock_gateway.get_items()
        self.assertEqual(len(items), 1)

        item_original = items[0]

        # Simula alteração manual (sem atualizar checksum)
        item_alterado = simular_alteracao_manual(
            item_original,
            campo='physical_progress',
            novo_valor=95.0  # Altera de ~71 para 95
        )

        # Atualiza no mock (simula edição manual no SharePoint)
        self.mock_gateway.items[item_original['id']] = item_alterado

        # Executa monitor de integridade
        items_atualizados = self.mock_gateway.get_items()
        inconsistencias = executar_monitor_integridade_mock(
            items_atualizados,
            mock_purview=self.mock_purview
        )

        # SLO: Alteração manual deve ser detectada
        self.assertEqual(len(inconsistencias), 1,
            "Monitor deve detectar 1 inconsistência")

        # Verifica que item foi marcado como inconsistente
        item_inconsistente = inconsistencias[0]
        self.assertEqual(item_inconsistente['status_flag'], 'inconsistente')

        # SLO: Evento de violação de integridade deve ser registrado no Purview
        eventos_violacao = self.mock_purview.get_events('integrity_violation')
        self.assertEqual(len(eventos_violacao), 1,
            "Purview deve ter registrado 1 evento de violação de integridade")

    def test_passo4_multiplas_alteracoes_manuais(self):
        """
        Teste Funcional Passo 4: Detecção de múltiplas alterações manuais.

        SLO: Taxa de detecção = 100%
        """
        # Importa 5 projetos
        dados_planilha = criar_lista_projetos_validos(quantidade=5)

        resultado = executar_pipeline_mock(
            dados_planilha,
            mock_gateway=self.mock_gateway,
            mock_purview=self.mock_purview
        )

        # Altera manualmente 3 dos 5 projetos
        items = self.mock_gateway.get_items()

        # Altera itens 0, 2, 4 (3 alterações)
        items[0] = simular_alteracao_manual(items[0], 'physical_progress', 99.0)
        items[2] = simular_alteracao_manual(items[2], 'risk_level', 'Crítico')
        items[4] = simular_alteracao_manual(items[4], 'financial_progress', 88.0)

        # Atualiza no gateway
        for i, item in enumerate(items):
            self.mock_gateway.items[item['id']] = item

        # Executa monitor
        items_atualizados = self.mock_gateway.get_items()
        inconsistencias = executar_monitor_integridade_mock(
            items_atualizados,
            mock_purview=self.mock_purview
        )

        # SLO: Todas as 3 alterações devem ser detectadas
        self.assertEqual(len(inconsistencias), 3,
            "Monitor deve detectar exatamente 3 inconsistências")

    def test_passo4_sem_alteracoes_sem_falsos_positivos(self):
        """
        Teste Funcional Passo 4: Sem alterações não deve gerar falsos positivos.

        SLO: Taxa de falsos positivos = 0%
        """
        # Importa projetos
        dados_planilha = criar_lista_projetos_validos(quantidade=5)

        resultado = executar_pipeline_mock(
            dados_planilha,
            mock_gateway=self.mock_gateway,
            mock_purview=self.mock_purview
        )

        # NÃO faz nenhuma alteração manual

        # Executa monitor
        items = self.mock_gateway.get_items()
        inconsistencias = executar_monitor_integridade_mock(
            items,
            mock_purview=self.mock_purview
        )

        # SLO: Não deve haver falsos positivos
        self.assertEqual(len(inconsistencias), 0,
            "Monitor não deve detectar inconsistências quando não há alterações")

    # ========================================================================
    # Testes de Conformidade com SLOs Gerais
    # ========================================================================

    def test_slo_taxa_inconsistencia_menor_1_porcento(self):
        """
        Teste SLO: Taxa de inconsistência ≤ 1%.

        Simula importação de 100 registros com 1% de inconsistência.
        """
        # 99 válidos + 1 inválido = 1% de inconsistência
        dados_planilha = criar_lista_projetos_validos(quantidade=99) + [
            criar_projeto_com_erro('email_invalido', 100)
        ]

        resultado = executar_pipeline_mock(
            dados_planilha,
            mock_gateway=self.mock_gateway,
            mock_purview=self.mock_purview
        )

        taxa_rejeicao = (resultado['registros_rejeitados'] / len(dados_planilha)) * 100

        # SLO: Taxa de inconsistência ≤ 1%
        self.assertLessEqual(taxa_rejeicao, 1.0,
            f"Taxa de rejeição {taxa_rejeicao:.2f}% deve ser ≤ 1%")

    def test_slo_versionamento_100_porcento(self):
        """
        Teste SLO: Versionamento de dados = 100%.

        Verifica que todas as operações são versionadas e auditadas.
        """
        # Importa projetos
        dados_planilha = criar_lista_projetos_validos(quantidade=10)

        resultado = executar_pipeline_mock(
            dados_planilha,
            mock_gateway=self.mock_gateway,
            mock_purview=self.mock_purview
        )

        # SLO: Cada registro importado deve ter evento de auditoria
        eventos = self.mock_purview.get_events()
        self.assertEqual(len(eventos), resultado['registros_importados'],
            "Todos os registros devem ter evento de auditoria no Purview")

        # Verifica que todos têm checksum (versionamento)
        items = self.mock_gateway.get_items()
        for item in items:
            self.assertIn('expected_checksum', item,
                "Todos os itens devem ter checksum para versionamento")
            self.assertIsNotNone(item['expected_checksum'])
            self.assertNotEqual(item['expected_checksum'], '')

    def test_fluxo_completo_end_to_end(self):
        """
        Teste E2E: Fluxo completo dos 4 passos do Cenário 2.

        1. Gestor envia planilha
        2. Pipeline valida e insere
        3. Compara indicadores
        4. Detecta alterações manuais
        """
        # PASSO 1: Gestor envia planilha com 10 projetos (8 válidos + 2 inválidos)
        dados_planilha = criar_lista_projetos_validos(quantidade=8) + [
            criar_projeto_com_erro('email_invalido', 9),
            criar_projeto_com_erro('percentual_acima_100', 10),
        ]

        # PASSO 2: Pipeline processa
        resultado = executar_pipeline_mock(
            dados_planilha,
            mock_gateway=self.mock_gateway,
            mock_purview=self.mock_purview
        )

        # Validações Passo 2
        self.assertEqual(resultado['registros_importados'], 8)
        self.assertEqual(resultado['registros_rejeitados'], 2)
        validar_estrutura_resultado_pipeline(resultado)

        # PASSO 3: Compara indicadores Power BI
        items_sharepoint = self.mock_gateway.get_items()
        records_for_snapshot = []
        for item in items_sharepoint:
            records_for_snapshot.append({
                'physical_progress': item['physical_progress'],
                'financial_progress': item['financial_progress'],
                'risk_level': item['risk_level']
            })

        powerbi_snapshot = MockPowerBISnapshot(records_for_snapshot)
        snapshot = powerbi_snapshot.get_snapshot()

        # Validações Passo 3
        self.assertEqual(snapshot['total_projects'], 8)
        self.assertIsNotNone(snapshot['avg_physical_progress'])

        # PASSO 4: Simula alteração manual e detecta
        item_para_alterar = items_sharepoint[0]
        item_alterado = simular_alteracao_manual(
            item_para_alterar,
            campo='physical_progress',
            novo_valor=99.9
        )
        self.mock_gateway.items[item_para_alterar['id']] = item_alterado

        # Executa monitor
        items_atualizados = self.mock_gateway.get_items()
        inconsistencias = executar_monitor_integridade_mock(
            items_atualizados,
            mock_purview=self.mock_purview
        )

        # Validações Passo 4
        self.assertEqual(len(inconsistencias), 1,
            "Alteração manual deve ser detectada")

        # Validação final: Todo o fluxo foi auditado
        total_eventos = len(self.mock_purview.get_events())
        self.assertGreaterEqual(total_eventos, 9,
            "Deve haver eventos de auditoria para imports + violação")

    def test_reporting_month_iso_timezone_nao_rejeita(self):
        """
        Garante que datas com timezone ISO (ex.: 2025-01-01T00:00:00Z) são aceitas.
        """
        dados_planilha = [criar_dados_projeto_valido(1)]
        dados_planilha[0]['reporting_month'] = '2025-01-01T00:00:00Z'

        resultado = executar_pipeline_mock(
            dados_planilha,
            mock_gateway=self.mock_gateway,
            mock_purview=self.mock_purview
        )

        self.assertEqual(resultado['registros_importados'], 1)
        self.assertEqual(resultado['registros_rejeitados'], 0)


if __name__ == '__main__':
    unittest.main()
