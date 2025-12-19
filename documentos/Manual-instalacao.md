<Table>
  <tr>
    <td><a href="https://www.metro.sp.gov.br/"><img src="img/logo-metrosp.png" alt="Metrô de São Paulo" border="0" width="350"></a></td>
    <td><a href="https://www.inteli.edu.br/"><img src="img/logo-Inteli.png" alt="Inteli - Instituto de Tecnologia e Liderança" border="0"></a></td>
  </tr>
</table>

# Manual de Instalação e Uso do Protótipo

# Nome do Projeto: <architecture of Sé>

## Integrantes:

- <a href="https://www.linkedin.com/in/vinicius-ibiapina/">Vinicius Ibiapina</a>
- <a href="https://www.linkedin.com/in/lucas-tort/">Lucas Tort</a>
- <a href="https://www.linkedin.com/in/lucas-nunes-matheus/">Lucas Nunes</a>
- <a href="https://www.linkedin.com/in/lucas-brasil9/">Lucas Brasil</a>
- <a href="https://www.linkedin.com/in/joao-souza-campos/">João Campos</a>
- <a href="https://www.linkedin.com/in/kauarodrigues/">Kauã Rodrigues</a>
- <a href="https://www.linkedin.com/in/kauanmassuia/">Kauan Massui</a>

## Grupo: Sé

Este manual explica como preparar o ambiente local, instalar dependências e executar o protótipo (suíte de testes e geração de gráficos) que evidencia os requisitos não funcionais de segurança, integridade e auditabilidade.

## 1. Pré-requisitos
- Git instalado: [https://git-scm.com/downloads](https://git-scm.com/downloads)
- Python 3.10 ou superior com `pip`: [https://www.python.org/downloads/](https://www.python.org/downloads/)
- Acesso a terminal/PowerShell com permissões para instalar pacotes Python
- Espaço em disco aproximado de 500 MB para dependências e artefatos de relatório

## 2. Obter o código
```bash
git clone https://github.com/Inteli-College/2025-2B-T13-ES08-G05.git
cd 2025-2B-T13-ES08-G05
```

## 3. Criar e ativar ambiente virtual
- macOS/Linux:
  ```bash
  python -m venv .venv
  source .venv/bin/activate
  ```
- Windows (PowerShell):
  ```powershell
  python -m venv .venv
  .venv\Scripts\Activate.ps1
  ```

> Dica: verifique a versão ativa com `python --version` após ativar o ambiente.

## 4. Instalar dependências
Dentro do ambiente virtual, execute:
```bash
python -m pip install --upgrade pip
pip install matplotlib numpy
```

Esses pacotes suportam a geração de gráficos e o processamento numérico usados na suíte de testes.

## 5. Estrutura relevante
- `documentos/`: documentação do projeto e artefatos (inclui este manual e a documentação geral).  
- `src/testes_validacao/`: suíte de testes automatizados para Segurança, Integridade e Auditabilidade.  
  - `run_all_tests.py`: executa todos os cenários.  
  - `reports/`: relatórios JSON e gráficos gerados após os testes.  

## 6. Executar o protótipo (testes e relatórios)
1. Certifique-se de que o ambiente virtual está ativo.  
2. Na raiz do repositório, execute:
   ```bash
   python src/testes_validacao/run_all_tests.py
   ```
3. Saídas geradas:
   - Relatório JSON: `src/testes_validacao/reports/test_results.json`
   - Gráficos: `src/testes_validacao/reports/graficos/`

## 7. Encerrar a sessão de desenvolvimento
- Para desativar o ambiente virtual:  
  ```bash
  deactivate
  ```
- Para reativar em outra sessão, retorne à pasta do projeto e execute o comando de ativação (passo 3).

## 8. Problemas comuns
- **Comando `python` chama Python 2.x**: use `python3`/`py` ou ajuste a associação padrão.  
- **Permissão negada ao ativar venv no Windows**: rode PowerShell como Administrador e habilite scripts com `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`.  
- **Falha ao instalar pacotes**: verifique conexão à internet e se o `pip` foi atualizado (`python -m pip install --upgrade pip`).  


## Licença/License
<img style="height:22px!important;margin-left:3px;vertical-align:text-bottom;" src="https://mirrors.creativecommons.org/presskit/icons/cc.svg?ref=chooser-v1"><img style="height:22px!important;margin-left:3px;vertical-align:text-bottom;" src="https://mirrors.creativecommons.org/presskit/icons/by.svg?ref=chooser-v1">
<p xmlns:cc="http://creativecommons.org/ns#" xmlns:dct="http://purl.org/dc/terms/">
  <a property="dct:title" rel="cc:attributionURL" href="https://github.com/Inteli-College/2025-2B-T13-ES08-G05">Repositório no GitHub</a>
  mantido por
  <a rel="cc:attributionURL dct:creator" property="cc:attributionName" href="https://www.inteli.edu.br/">Inteli</a> e pelos integrantes
  <a href="https://github.com/souzajv">João Victor de Souza Campos</a>,
  <a href="https://github.com/kauanmassuia">Kauan Massuia</a>,
  <a href="https://github.com/kauarodriguessss">Kauã Rodrigues</a>,
  <a href="https://github.com/lucastort1">Lucas Cozzolino Tort</a>,
  <a href="https://github.com/lucas-nunes-matheus">Lucas Matheus Nunes</a>,
  <a href="https://github.com/lucasbrasil9">Lucas Paiva Brasil</a>,
  <a href="https://github.com/Viniciusibin">Vinícius Ibiapina</a>
  está licenciado sob a
  <a href="https://creativecommons.org/licenses/by/4.0/?ref=chooser-v1" target="_blank" rel="license noopener noreferrer">CC BY 4.0</a>.
</p>