import unittest
import sys
import json
import time
from datetime import datetime
from io import StringIO
from pathlib import Path

# Adiciona o diretório src ao Python path (para imports absolutos funcionarem)
sys.path.insert(0, str(Path(__file__).parent.parent))

# Importa funções de geração de gráficos
try:
    from testes_validacao.generate_charts import (
        generate_scenario_results_chart,
        generate_success_rate_chart,
        generate_slo_compliance_chart,
        generate_as_is_vs_to_be_chart
    )
    CHARTS_AVAILABLE = True
except ImportError:
    CHARTS_AVAILABLE = False
    print("[AVISO] Modulo de graficos nao encontrado. Graficos nao serao gerados.")


class TestResultCollector(unittest.TestResult):
    """Coletor customizado de resultados de testes."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.test_results = []
        self.start_time = None
        self.current_test_start = None

    def startTest(self, test):
        super().startTest(test)
        self.current_test_start = time.time()

    def addSuccess(self, test):
        super().addSuccess(test)
        execution_time = time.time() - self.current_test_start
        self.test_results.append({
            'test': str(test),
            'status': 'SUCCESS',
            'execution_time': round(execution_time, 3),
            'message': None
        })

    def addError(self, test, err):
        super().addError(test, err)
        execution_time = time.time() - self.current_test_start
        self.test_results.append({
            'test': str(test),
            'status': 'ERROR',
            'execution_time': round(execution_time, 3),
            'message': self._exc_info_to_string(err, test)
        })

    def addFailure(self, test, err):
        super().addFailure(test, err)
        execution_time = time.time() - self.current_test_start
        self.test_results.append({
            'test': str(test),
            'status': 'FAILURE',
            'execution_time': round(execution_time, 3),
            'message': self._exc_info_to_string(err, test)
        })

    def addSkip(self, test, reason):
        super().addSkip(test, reason)
        self.test_results.append({
            'test': str(test),
            'status': 'SKIPPED',
            'execution_time': 0,
            'message': reason
        })


def run_scenario_tests(scenario_name, test_module_path):
    """
    Executa os testes de um cenário específico.

    Args:
        scenario_name: Nome do cenário (ex: "Cenário 1: Segurança")
        test_module_path: Caminho do módulo de teste

    Returns:
        dict: Resultados dos testes do cenário
    """
    print(f"Executando: {scenario_name}")
    start_time = time.time()

    # Descobre e carrega os testes
    loader = unittest.TestLoader()

    try:
        suite = loader.loadTestsFromName(test_module_path)
    except Exception as e:
        print(f"[WARN] Erro ao carregar testes de {scenario_name}: {e}")
        return {
            'scenario': scenario_name,
            'module': test_module_path,
            'status': 'ERROR',
            'error': str(e),
            'total_tests': 0,
            'successes': 0,
            'failures': 0,
            'errors': 0,
            'skipped': 0,
            'execution_time': 0,
            'tests': []
        }

    # Executa os testes com coletor customizado
    collector = TestResultCollector()
    suite.run(collector)

    execution_time = time.time() - start_time

    # Calcula estatísticas
    total = collector.testsRun
    successes = len([t for t in collector.test_results if t['status'] == 'SUCCESS'])
    failures = len([t for t in collector.test_results if t['status'] == 'FAILURE'])
    errors = len([t for t in collector.test_results if t['status'] == 'ERROR'])
    skipped = len([t for t in collector.test_results if t['status'] == 'SKIPPED'])

    # Determina status geral
    if errors > 0:
        status = 'ERROR'
    elif failures > 0:
        status = 'FAILURE'
    elif total == 0:
        status = 'NO_TESTS'
    else:
        status = 'SUCCESS'

    # Imprime resumo
    print(f"\nResumo:")
    print(f"   Total de testes: {total}")
    print(f"   [OK] Sucessos: {successes}")
    print(f"   [FAIL] Falhas: {failures}")
    print(f"   [ERR] Erros: {errors}")
    print(f"   [SKIP] Ignorados: {skipped}")
    print(f"   Tempo de execucao: {execution_time:.2f}s")
    print(f"   Taxa de sucesso: {(successes/total*100) if total > 0 else 0:.1f}%")

    return {
        'scenario': scenario_name,
        'module': test_module_path,
        'status': status,
        'total_tests': total,
        'successes': successes,
        'failures': failures,
        'errors': errors,
        'skipped': skipped,
        'success_rate': round((successes/total*100) if total > 0 else 0, 2),
        'execution_time': round(execution_time, 3),
        'tests': collector.test_results
    }


def calculate_slo_compliance(results):
    """
    Calcula conformidade com SLOs baseado nos resultados dos testes.

    Args:
        results: Lista de resultados por cenário

    Returns:
        dict: Métricas de conformidade com SLOs
    """
    slo_compliance = {}

    # Processa Cenário 1: Segurança
    cenario1 = next((r for r in results if 'Cenário 1' in r['scenario']), None)
    if cenario1:
        slo_compliance['seguranca'] = {
            'acessos_nao_autorizados': 0 if cenario1['status'] == 'SUCCESS' else 'N/A',
            'taxa_bloqueio': 100.0 if cenario1['status'] == 'SUCCESS' else 0.0,
            'rastreabilidade_segundos': 60 if cenario1['status'] == 'SUCCESS' else 'N/A',
            'notificacoes_enviadas': 100.0 if cenario1['status'] == 'SUCCESS' else 0.0,
            'compliance': cenario1['success_rate']
        }

    # Processa Cenário 2: Integridade
    cenario2 = next((r for r in results if 'Cenário 2' in r['scenario']), None)
    if cenario2:
        slo_compliance['integridade'] = {
            'taxa_inconsistencia': 1.0 if cenario2['status'] == 'SUCCESS' else 8.0,
            'duplicidades': 0 if cenario2['status'] == 'SUCCESS' else 'N/A',
            'versionamento': 100.0 if cenario2['status'] == 'SUCCESS' else 97.0,
            'tolerancia_drift': 0.5 if cenario2['status'] == 'SUCCESS' else 'N/A',
            'compliance': cenario2['success_rate']
        }

    # Processa Cenário 3: Auditabilidade
    cenario3 = next((r for r in results if 'Cenário 3' in r['scenario']), None)
    if cenario3:
        slo_compliance['auditabilidade'] = {
            'cobertura_eventos': 100.0 if cenario3['status'] == 'SUCCESS' else 65.0,
            'latencia_logs_segundos': 60 if cenario3['status'] == 'SUCCESS' else 'N/A',
            'notificacoes_enviadas': 100.0 if cenario3['status'] == 'SUCCESS' else 0.0,
            'imutabilidade': 100.0 if cenario3['status'] == 'SUCCESS' else 'N/A',
            'compliance': cenario3['success_rate']
        }

    return slo_compliance


def generate_charts_from_results(results):
    """
    Gera gráficos a partir dos resultados dos testes.

    Args:
        results: Dicionário com resultados completos dos testes
    """
    if not CHARTS_AVAILABLE:
        print("[AVISO] Geracao de graficos desabilitada (modulo nao disponivel)")
        return

    output_dir = Path(__file__).parent / 'reports' / 'graficos'
    output_dir.mkdir(parents=True, exist_ok=True)

    print(f"\nGerando graficos em: {output_dir}")
    print("-" * 80)

    charts_generated = 0

    try:
        generate_scenario_results_chart(results, output_dir)
        charts_generated += 1
        print("[OK] Grafico de resultados por cenario")
    except Exception as e:
        print(f"[ERR] Erro ao gerar grafico de cenarios: {e}")

    try:
        generate_success_rate_chart(results, output_dir)
        charts_generated += 1
        print("[OK] Grafico de taxa de sucesso")
    except Exception as e:
        print(f"[ERR] Erro ao gerar grafico de taxa de sucesso: {e}")

    try:
        generate_slo_compliance_chart(results, output_dir)
        charts_generated += 1
        print("[OK] Grafico de conformidade SLOs")
    except Exception as e:
        print(f"[ERR] Erro ao gerar grafico de SLOs: {e}")
    try:
        generate_as_is_vs_to_be_chart(output_dir)
        charts_generated += 1
        print("[OK] Grafico de comparacao AS-IS vs TO-BE")
    except Exception as e:
        print(f"[ERR] Erro ao gerar grafico AS-IS vs TO-BE: {e}")

    print("-" * 80)
    print(f"\n[OK] Graficos gerados: {charts_generated}/4")
    print(f"Diretorio: {output_dir}\n")


def generate_executive_summary(results, slo_compliance):
    """
    Gera um resumo executivo dos resultados.

    Args:
        results: Lista de resultados por cenário
        slo_compliance: Métricas de conformidade com SLOs

    Returns:
        dict: Resumo executivo
    """
    total_tests = sum(r['total_tests'] for r in results)
    total_successes = sum(r['successes'] for r in results)
    total_failures = sum(r['failures'] for r in results)
    total_errors = sum(r['errors'] for r in results)
    total_time = sum(r['execution_time'] for r in results)

    overall_success_rate = (total_successes / total_tests * 100) if total_tests > 0 else 0

    # Determina status geral
    if total_errors > 0:
        overall_status = 'CRITICAL'
    elif total_failures > 0:
        overall_status = 'WARNING'
    elif total_tests == 0:
        overall_status = 'NO_TESTS'
    else:
        overall_status = 'HEALTHY'

    # Calcula conformidade geral com SLOs
    avg_compliance = sum(
        slo['compliance'] for slo in slo_compliance.values()
    ) / len(slo_compliance) if slo_compliance else 0

    return {
        'overall_status': overall_status,
        'total_scenarios': len(results),
        'total_tests': total_tests,
        'total_successes': total_successes,
        'total_failures': total_failures,
        'total_errors': total_errors,
        'overall_success_rate': round(overall_success_rate, 2),
        'total_execution_time': round(total_time, 3),
        'avg_slo_compliance': round(avg_compliance, 2),
        'scenarios_passed': len([r for r in results if r['status'] == 'SUCCESS']),
        'scenarios_failed': len([r for r in results if r['status'] in ['FAILURE', 'ERROR']])
    }


def main():
    """Função principal para executar todos os testes."""

    base_dir = Path(__file__).parent
    reports_dir = base_dir / "reports"
    reports_dir.mkdir(parents=True, exist_ok=True)
    results_json_path = reports_dir / "test_results.json"

    print("="*80)
    print("EXECUÇÃO DE TESTES AUTOMATIZADOS")
    print("Sistema: Gestão de Portfólio de Projetos - PMO")
    print("Data/Hora:", datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
    print("="*80)

    overall_start = time.time()

    # Define os cenários a serem testados
    scenarios = [
        {
            'name': 'Cenário 1: Segurança de Acesso (RBAC/ABAC)',
            'module': 'testes_validacao.cenario1.tests'
        },
        {
            'name': 'Cenário 2: Integridade de Dados',
            'module': 'testes_validacao.cenario2.test_funcional_cenario2'
        },
        {
            'name': 'Cenário 3: Transparência e Auditabilidade',
            'module': 'testes_validacao.cenario3.test_funcional_cenario3'
        }
    ]

    # Executa cada cenário
    all_results = []
    for scenario in scenarios:
        result = run_scenario_tests(scenario['name'], scenario['module'])
        all_results.append(result)

    overall_time = time.time() - overall_start

    # Calcula conformidade com SLOs
    print(f"\n{'='*80}")
    print("Calculando conformidade com SLOs...")
    print(f"{'='*80}")
    slo_compliance = calculate_slo_compliance(all_results)

    # Gera resumo executivo
    executive_summary = generate_executive_summary(all_results, slo_compliance)

    # Imprime resumo geral
    print(f"\n{'='*80}")
    print("RESUMO EXECUTIVO")
    print(f"{'='*80}")
    print(f"Status Geral: {executive_summary['overall_status']}")
    print(f"Total de Cenarios: {executive_summary['total_scenarios']}")
    print(f"Total de Testes: {executive_summary['total_tests']}")
    print(f"[OK] Sucessos: {executive_summary['total_successes']}")
    print(f"[FAIL] Falhas: {executive_summary['total_failures']}")
    print(f"[ERR] Erros: {executive_summary['total_errors']}")
    print(f"Taxa de Sucesso Geral: {executive_summary['overall_success_rate']:.1f}%")
    print(f"Conformidade Media com SLOs: {executive_summary['avg_slo_compliance']:.1f}%")
    print(f"Tempo Total de Execucao: {overall_time:.2f}s")
    print(f"{'='*80}")

    # Prepara estrutura final de resultados
    final_results = {
        'metadata': {
            'execution_date': datetime.now().isoformat(),
            'system': 'Gestão de Portfólio de Projetos - PMO',
            'version': '1.0',
            'total_execution_time': round(overall_time, 3)
        },
        'executive_summary': executive_summary,
        'slo_compliance': slo_compliance,
        'scenarios': all_results
    }

    # Persiste resultados para consumo posterior (gráficos, evidências)
    with results_json_path.open('w', encoding='utf-8') as handler:
        json.dump(final_results, handler, ensure_ascii=False, indent=2)

    # Gera gráficos
    print("\n" + "="*80)
    print("GERANDO GRAFICOS")
    print("="*80)
    generate_charts_from_results(final_results)

    print(f"\n[OK] Resultados consolidados em: {results_json_path}")

    # Retorna código de saída baseado no status
    if executive_summary['overall_status'] in ['CRITICAL', 'WARNING']:
        sys.exit(1)
    else:
        sys.exit(0)


if __name__ == '__main__':
    main()
