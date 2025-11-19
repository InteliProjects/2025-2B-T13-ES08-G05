import json
import matplotlib
matplotlib.use('Agg')  # Backend sem interface gráfica
import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path
from datetime import datetime

# Configurações de estilo
plt.style.use('seaborn-v0_8-darkgrid')
COLORS = {
    'success': '#2ecc71',
    'failure': '#e74c3c',
    'error': '#e67e22',
    'warning': '#f39c12',
    'info': '#3498db',
    'primary': '#34495e'
}


def load_test_results(file_path):
    """Carrega os resultados dos testes do arquivo JSON."""
    with open(file_path, 'r', encoding='utf-8') as f:
        return json.load(f)


def generate_scenario_results_chart(results, output_dir):
    """
    Gera gráfico de barras com resultados por cenário.

    Args:
        results: Dados dos resultados
        output_dir: Diretório de saída
    """
    scenarios = results['scenarios']

    # Prepara dados
    names = [s['scenario'].split(':')[1].strip()[:20] for s in scenarios]
    successes = [s['successes'] for s in scenarios]
    failures = [s['failures'] for s in scenarios]
    errors = [s['errors'] for s in scenarios]

    # Cria gráfico
    x = np.arange(len(names))
    width = 0.25

    fig, ax = plt.subplots(figsize=(12, 6))

    bars1 = ax.bar(x - width, successes, width, label='Sucessos',
                   color=COLORS['success'])
    bars2 = ax.bar(x, failures, width, label='Falhas',
                   color=COLORS['failure'])
    bars3 = ax.bar(x + width, errors, width, label='Erros',
                   color=COLORS['error'])

    # Configurações
    ax.set_xlabel('Cenário', fontsize=12, fontweight='bold')
    ax.set_ylabel('Número de Testes', fontsize=12, fontweight='bold')
    ax.set_title('Resultados de Testes por Cenário', fontsize=14, fontweight='bold')
    ax.set_xticks(x)
    ax.set_xticklabels(names, rotation=15, ha='right')
    ax.legend()
    ax.grid(axis='y', alpha=0.3)

    # Adiciona valores nas barras
    for bars in [bars1, bars2, bars3]:
        for bar in bars:
            height = bar.get_height()
            if height > 0:
                ax.text(bar.get_x() + bar.get_width()/2., height,
                       f'{int(height)}',
                       ha='center', va='bottom', fontsize=10)

    plt.tight_layout()
    output_file = output_dir / 'resultados_por_cenario.png'
    plt.savefig(output_file, dpi=300, bbox_inches='tight')
    plt.close()

    print(f"[OK] Grafico salvo: {output_file.name}")
    return output_file


def generate_success_rate_chart(results, output_dir):
    """
    Gera gráfico de barras horizontais com taxa de sucesso por cenário.

    Args:
        results: Dados dos resultados
        output_dir: Diretório de saída
    """
    scenarios = results['scenarios']

    # Prepara dados
    names = [s['scenario'].split(':')[1].strip()[:25] for s in scenarios]
    success_rates = [s['success_rate'] for s in scenarios]

    # Define cores baseadas na taxa de sucesso
    colors = [COLORS['success'] if rate >= 80 else
              COLORS['warning'] if rate >= 50 else
              COLORS['failure'] for rate in success_rates]

    # Cria gráfico
    fig, ax = plt.subplots(figsize=(10, 6))

    y_pos = np.arange(len(names))
    bars = ax.barh(y_pos, success_rates, color=colors, alpha=0.8)

    # Configurações
    ax.set_yticks(y_pos)
    ax.set_yticklabels(names)
    ax.set_xlabel('Taxa de Sucesso (%)', fontsize=12, fontweight='bold')
    ax.set_title('Taxa de Sucesso por Cenário', fontsize=14, fontweight='bold')
    ax.set_xlim(0, 105)
    ax.grid(axis='x', alpha=0.3)

    # Adiciona valores nas barras
    for i, (bar, rate) in enumerate(zip(bars, success_rates)):
        ax.text(rate + 2, i, f'{rate:.1f}%',
                va='center', fontsize=11, fontweight='bold')

    # Adiciona linha de referência (meta: 100%)
    ax.axvline(x=100, color='green', linestyle='--', linewidth=2,
               alpha=0.5, label='Meta: 100%')
    ax.legend()

    plt.tight_layout()
    output_file = output_dir / 'taxa_sucesso_cenarios.png'
    plt.savefig(output_file, dpi=300, bbox_inches='tight')
    plt.close()

    print(f"[OK] Grafico salvo: {output_file.name}")
    return output_file


def generate_slo_compliance_chart(results, output_dir):
    """
    Gera gráfico de conformidade com SLOs.

    Args:
        results: Dados dos resultados
        output_dir: Diretório de saída
    """
    slo_data = results['slo_compliance']

    # Prepara dados
    rnfs = ['Segurança', 'Integridade', 'Auditabilidade']
    compliance = [
        slo_data['seguranca']['compliance'],
        slo_data['integridade']['compliance'],
        slo_data['auditabilidade']['compliance']
    ]

    # Define cores baseadas na conformidade
    colors = [COLORS['success'] if c >= 80 else
              COLORS['warning'] if c >= 50 else
              COLORS['failure'] for c in compliance]

    # Cria gráfico
    fig, ax = plt.subplots(figsize=(10, 6))

    x_pos = np.arange(len(rnfs))
    bars = ax.bar(x_pos, compliance, color=colors, alpha=0.8, width=0.6)

    # Configurações
    ax.set_xticks(x_pos)
    ax.set_xticklabels(rnfs, fontsize=12)
    ax.set_ylabel('Conformidade (%)', fontsize=12, fontweight='bold')
    ax.set_title('Conformidade com SLOs por RNF', fontsize=14, fontweight='bold')
    ax.set_ylim(0, 110)
    ax.grid(axis='y', alpha=0.3)

    # Adiciona valores nas barras
    for bar, value in zip(bars, compliance):
        height = bar.get_height()
        ax.text(bar.get_x() + bar.get_width()/2., height + 2,
               f'{value:.1f}%',
               ha='center', va='bottom', fontsize=12, fontweight='bold')

    # Adiciona linha de referência (meta: 100%)
    ax.axhline(y=100, color='green', linestyle='--', linewidth=2,
               alpha=0.5, label='Meta: 100%')

    # Adiciona linha de alerta (limite: 80%)
    ax.axhline(y=80, color='orange', linestyle=':', linewidth=2,
               alpha=0.5, label='Alerta: 80%')

    ax.legend()

    plt.tight_layout()
    output_file = output_dir / 'conformidade_slos.png'
    plt.savefig(output_file, dpi=300, bbox_inches='tight')
    plt.close()

    print(f"[OK] Grafico salvo: {output_file.name}")
    return output_file


def generate_as_is_vs_to_be_chart(output_dir):
    """
    Gera gráfico comparativo AS-IS vs TO-BE baseado em dados de simulação de Markov.

    Args:
        output_dir: Diretório de saída
    """
    # Dados da simulação de Cadeia de Markov (baseados no Projeto.md)
    categories = ['Integridade\nde Dados', 'Taxa de\nIncidentes', 'Tempo até\nIncidente\n(passos)']

    as_is = [67.58, 32.42, 2.08]
    to_be = [99.79, 0.21, 99.72]

    # Normaliza tempo até incidente para escala percentual
    as_is_normalized = [67.58, 32.42, 2.08]
    to_be_normalized = [99.79, 0.21, 99.72]

    # Cria gráfico
    x = np.arange(len(categories))
    width = 0.35

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 6))

    # Gráfico 1: Integridade e Incidentes
    bars1 = ax1.bar(x[:2] - width/2, as_is[:2], width,
                    label='AS-IS (Sistema Atual)', color='#e74c3c', alpha=0.8)
    bars2 = ax1.bar(x[:2] + width/2, to_be[:2], width,
                    label='TO-BE (Sistema Novo)', color='#2ecc71', alpha=0.8)

    ax1.set_ylabel('Percentual (%)', fontsize=12, fontweight='bold')
    ax1.set_title('Comparação AS-IS vs TO-BE:\nIntegridade e Incidentes',
                  fontsize=13, fontweight='bold')
    ax1.set_xticks(x[:2])
    ax1.set_xticklabels(categories[:2])
    ax1.legend()
    ax1.grid(axis='y', alpha=0.3)
    ax1.set_ylim(0, 110)

    # Adiciona valores nas barras
    for bars in [bars1, bars2]:
        for bar in bars:
            height = bar.get_height()
            ax1.text(bar.get_x() + bar.get_width()/2., height + 2,
                    f'{height:.2f}%',
                    ha='center', va='bottom', fontsize=10, fontweight='bold')

    # Gráfico 2: Tempo até Incidente
    bars3 = ax2.bar([0 - width/2], [as_is[2]], width,
                    label='AS-IS (Sistema Atual)', color='#e74c3c', alpha=0.8)
    bars4 = ax2.bar([0 + width/2], [to_be[2]], width,
                    label='TO-BE (Sistema Novo)', color='#2ecc71', alpha=0.8)

    ax2.set_ylabel('Número de Passos', fontsize=12, fontweight='bold')
    ax2.set_title('Comparação AS-IS vs TO-BE:\nTempo Médio até Incidente',
                  fontsize=13, fontweight='bold')
    ax2.set_xticks([0])
    ax2.set_xticklabels([categories[2]])
    ax2.legend()
    ax2.grid(axis='y', alpha=0.3)

    # Adiciona valores nas barras
    for bars in [bars3, bars4]:
        for bar in bars:
            height = bar.get_height()
            ax2.text(bar.get_x() + bar.get_width()/2., height + 2,
                    f'{height:.2f}',
                    ha='center', va='bottom', fontsize=10, fontweight='bold')

    plt.tight_layout()
    output_file = output_dir / 'comparacao_as_is_vs_to_be.png'
    plt.savefig(output_file, dpi=300, bbox_inches='tight')
    plt.close()

    print(f"[OK] Grafico salvo: {output_file.name}")
    return output_file


def generate_executive_dashboard(results, output_dir):
    """
    Gera dashboard executivo com múltiplas visualizações.

    Args:
        results: Dados dos resultados
        output_dir: Diretório de saída
    """
    summary = results['executive_summary']
    slo_data = results['slo_compliance']

    # Cria figura com subplots
    fig = plt.figure(figsize=(16, 10))
    gs = fig.add_gridspec(3, 3, hspace=0.4, wspace=0.4)

    # 1. KPIs principais (texto)
    ax1 = fig.add_subplot(gs[0, :])
    ax1.axis('off')

    status_color = (COLORS['success'] if summary['overall_status'] == 'HEALTHY'
                   else COLORS['warning'] if summary['overall_status'] == 'WARNING'
                   else COLORS['failure'])

    kpi_text = f"""
    DASHBOARD EXECUTIVO - TESTES AUTOMATIZADOS
    Data: {datetime.now().strftime('%Y-%m-%d %H:%M')}

    Status Geral: {summary['overall_status']}  |  Taxa de Sucesso: {summary['overall_success_rate']:.1f}%  |  Conformidade SLO: {summary['avg_slo_compliance']:.1f}%
    Total de Testes: {summary['total_tests']}  |  Sucessos: {summary['total_successes']}  |  Falhas: {summary['total_failures']}  |  Erros: {summary['total_errors']}
    """

    ax1.text(0.5, 0.5, kpi_text, transform=ax1.transAxes,
            fontsize=11, verticalalignment='center', horizontalalignment='center',
            bbox=dict(boxstyle='round', facecolor=status_color, alpha=0.2),
            family='monospace', fontweight='bold')

    # 2. Taxa de sucesso por cenário
    ax2 = fig.add_subplot(gs[1, :2])
    scenarios = results['scenarios']
    names = [s['scenario'].split(':')[1].strip()[:15] for s in scenarios]
    success_rates = [s['success_rate'] for s in scenarios]
    colors = [COLORS['success'] if rate >= 80 else COLORS['warning'] if rate >= 50 else COLORS['failure'] for rate in success_rates]

    bars = ax2.barh(names, success_rates, color=colors, alpha=0.8)
    ax2.set_xlabel('Taxa de Sucesso (%)', fontweight='bold')
    ax2.set_title('Taxa de Sucesso por Cenário', fontweight='bold')
    ax2.set_xlim(0, 105)
    ax2.grid(axis='x', alpha=0.3)

    for bar, rate in zip(bars, success_rates):
        ax2.text(rate + 2, bar.get_y() + bar.get_height()/2, f'{rate:.0f}%',
                va='center', fontsize=9, fontweight='bold')

    # 3. Conformidade com SLOs
    ax3 = fig.add_subplot(gs[1, 2])
    rnfs = ['Seg', 'Int', 'Aud']
    compliance = [slo_data['seguranca']['compliance'],
                 slo_data['integridade']['compliance'],
                 slo_data['auditabilidade']['compliance']]
    colors_slo = [COLORS['success'] if c >= 80 else COLORS['warning'] if c >= 50 else COLORS['failure'] for c in compliance]

    bars = ax3.bar(rnfs, compliance, color=colors_slo, alpha=0.8)
    ax3.set_ylabel('Conformidade (%)', fontweight='bold')
    ax3.set_title('SLOs por RNF', fontweight='bold')
    ax3.set_ylim(0, 110)
    ax3.grid(axis='y', alpha=0.3)
    ax3.axhline(y=100, color='green', linestyle='--', alpha=0.5)

    for bar, value in zip(bars, compliance):
        height = bar.get_height()
        ax3.text(bar.get_x() + bar.get_width()/2., height + 2,
                f'{value:.0f}%', ha='center', va='bottom', fontsize=9, fontweight='bold')

    # 4. Distribuição de resultados (pizza)
    ax4 = fig.add_subplot(gs[2, :2])
    sizes = [summary['total_successes'], summary['total_failures'], summary['total_errors']]
    labels = [f'Sucessos\n({summary["total_successes"]})',
             f'Falhas\n({summary["total_failures"]})',
             f'Erros\n({summary["total_errors"]})']
    colors_pie = [COLORS['success'], COLORS['failure'], COLORS['error']]

    ax4.pie(sizes, labels=labels, colors=colors_pie, autopct='%1.1f%%',
           startangle=90, textprops={'fontsize': 10, 'fontweight': 'bold'})
    ax4.set_title('Distribuição de Resultados', fontweight='bold')

    # 5. Tempo de execução
    ax5 = fig.add_subplot(gs[2, 2])
    scenario_names = [s['scenario'].split(':')[0].strip()[-1] for s in scenarios]
    exec_times = [s['execution_time'] for s in scenarios]

    bars = ax5.bar(scenario_names, exec_times, color=COLORS['info'], alpha=0.8)
    ax5.set_ylabel('Tempo (s)', fontweight='bold')
    ax5.set_title('Tempo de Execução', fontweight='bold')
    ax5.grid(axis='y', alpha=0.3)

    for bar, time_val in zip(bars, exec_times):
        height = bar.get_height()
        ax5.text(bar.get_x() + bar.get_width()/2., height,
                f'{time_val:.2f}s', ha='center', va='bottom', fontsize=9)

    plt.suptitle('Dashboard Executivo - Testes Automatizados',
                fontsize=16, fontweight='bold', y=0.98)

    output_file = output_dir / 'dashboard_executivo.png'
    plt.savefig(output_file, dpi=300, bbox_inches='tight')
    plt.close()

    print(f"[OK] Grafico salvo: {output_file.name}")
    return output_file


def main():
    """Função principal."""
    print("="*80)
    print("GERACAO DE GRAFICOS DE TESTES AUTOMATIZADOS")
    print("="*80)

    # Define caminhos
    base_dir = Path(__file__).parent
    results_file = base_dir / 'reports' / 'test_results.json'
    output_dir = base_dir / 'reports' / 'graficos'

    # Cria diretório de saída
    output_dir.mkdir(parents=True, exist_ok=True)

    # Carrega resultados
    print(f"\nCarregando resultados de: {results_file}")
    results = load_test_results(results_file)
    print(f"[OK] Resultados carregados com sucesso")

    # Gera gráficos
    print(f"\nGerando graficos em: {output_dir}")
    print("-" * 80)

    charts = []

    try:
        charts.append(generate_scenario_results_chart(results, output_dir))
    except Exception as e:
        print(f"[ERR] Erro ao gerar grafico de cenarios: {e}")

    try:
        charts.append(generate_success_rate_chart(results, output_dir))
    except Exception as e:
        print(f"[ERR] Erro ao gerar grafico de taxa de sucesso: {e}")

    try:
        charts.append(generate_slo_compliance_chart(results, output_dir))
    except Exception as e:
        print(f"[ERR] Erro ao gerar grafico de SLOs: {e}")

    try:
        charts.append(generate_overall_status_chart(results, output_dir))
    except Exception as e:
        print(f"[ERR] Erro ao gerar grafico de distribuicao: {e}")

    try:
        charts.append(generate_as_is_vs_to_be_chart(output_dir))
    except Exception as e:
        print(f"[ERR] Erro ao gerar grafico AS-IS vs TO-BE: {e}")

    # Resumo
    print("-" * 80)
    print(f"\n[OK] Geracao concluida!")
    print(f"Total de graficos gerados: {len([c for c in charts if c])}")
    print(f"Diretorio de saida: {output_dir}")
    print("="*80)


if __name__ == '__main__':
    main()
