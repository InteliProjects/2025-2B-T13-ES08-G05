<Table>
  <tr>
    <td><a href= "https://www.metro.sp.gov.br/"><img src="img/logo-metrosp.png" alt="Centro Paula Souza" border="0" width=350></td>
    <td>
      <a href= "https://www.inteli.edu.br/"><img src="img/logo-Inteli.png" alt="Inteli - Instituto de Tecnologia e Liderança" border="0"></a>
    </td>
  </tr>
</table>

# Nome do Projeto: <architecture of Sé>

## Nome do Grupo: <Grupo Sé>

## Integrantes:

- <a href="https://www.linkedin.com/in/vinicius-ibiapina/">Vinicius Ibiapina</a>
- <a href="https://www.linkedin.com/in/lucas-tort/">Lucas Tort</a>
- <a href="https://www.linkedin.com/in/lucas-nunes-matheus/">Lucas Nunes</a>
- <a href="https://www.linkedin.com/in/lucas-brasil9/">Lucas Brasil</a>
- <a href="https://www.linkedin.com/in/joao-souza-campos/">João Campos</a>
- <a href="https://www.linkedin.com/in/kauarodrigues/">Kauã Rodrigues</a>
- <a href="https://www.linkedin.com/in/kauanmassuia/">Kauan Massui</a>

## Sumário

- [1. Introdução](#1-introdução)
  - [1.1 Termos e Abreviações](#11-termos-e-abreviações)
  - [1.2 Contexto e Motivação](#12-contexto-e-motivação)
  - [1.3 Objetivo](#13-objetivo)
- [2. Descrição do Sistema Atual](#2-descrição-do-sistema-atual)
  - [2.1 Visão Geral e Contexto de Negócio](#21-visão-geral-e-contexto-de-negócio)
  - [2.2 Riscos e Oportunidades](#22-riscos-e-oportunidades)
- [3. Visão de Modelo Comportamental (Simulação do Sistema Atual)](#3-visão-de-modelo-comportamental-simulação-do-sistema-atual)
  - [3.1 Estrutura Estática do Modelo](#31-estrutura-estática-do-modelo)
  - [3.2 Modelagem Comportamental e Simulação dos RNFs](#32-modelagem-comportamental-e-simulação-dos-rnfs)
  - [3.3 Consolidação dos Resultados da Simulação](#33-consolidação-dos-resultados-da-simulação)
- [4. Arquitetura do Sistema Novo – Especificação de Requisitos](#4-arquitetura-do-sistema-novo--especificação-de-requisitos)
  - [4.1 Requisitos Não Funcionais do Sistema Novo](#41-requisitos-não-funcionais-do-sistema-novo)
  - [4.2 Justificativas e Melhorias Esperadas](#42-justificativas-e-melhorias-esperadas)
  - [4.3 Consolidação dos Requisitos e Diretrizes para a Nova Arquitetura](#43-consolidação-dos-requisitos-e-diretrizes-para-a-nova-arquitetura)
- [5. Avaliação dos Mecanismos Utilizados no Sistema Atual (Diagnóstico ATAM)](#5-avaliação-dos-mecanismos-utilizados-no-sistema-atual-diagnóstico-atam)
  - [5.1 Revisão do Mapa de RNFs e Vulnerabilidades](#51-revisão-do-mapa-de-rnfs-e-vulnerabilidades)
  - [5.2 Táticas Arquiteturais e Componentes Adotados](#52-táticas-arquiteturais-e-componentes-adotados)
  - [5.3 Análise de Causas e Impactos](#53-análise-de-causas-e-impactos)
- [6. Especificação da Solução Técnica do Sistema Novo](#6-especificação-da-solução-técnica-do-sistema-novo)
  - [6.1 Revisão do Mapa de RNFs do Sistema Novo](#61-revisão-do-mapa-de-rnfs-do-sistema-novo)
  - [6.2 Táticas Arquiteturais e Componentes Adotados](#62-táticas-arquiteturais-e-componentes-adotados)
  - [6.3 Justificativas Arquiteturais e Racional das Decisões](#63-justificativas-arquiteturais-e-racional-das-decisões)
  - [6.4 Consolidação Técnica da Solução](#64-consolidação-técnica-da-solução)
- [7. Simulação do Sistema Novo](#7-simulação-do-sistema-novo)
- [8. Implementação dos Mecanismos Arquiteturais](#8-implementação-dos-mecanismos-arquiteturais)
  - [8.1 Testes e Validação dos Mecanismos](#81-testes-e-validação-dos-mecanismos)
- [9. Revisão do Modelo de Simulação do Sistema Novo](#9-revisão-do-modelo-de-simulação-do-sistema-novo)
- [10. Ajustes na Implementação](#10-ajustes-na-implementação)
- [11. Evidências de Testes Não Funcionais](#11-evidências-de-testes-não-funcionais)
- [12. Medição e Avaliação do Sistema Novo](#12-medição-e-avaliação-do-sistema-novo)
- [13. Tradeoffs Arquiteturais](#13-tradeoffs-arquiteturais)
- [14. A construir](#14-a-construir)
- [Referências](#referências)

# Projeto · Módulo 08 – Arquitetura Digital Segura e Tolerante a Falhas

---

# 1. Introdução

## 1.1 Termos e Abreviações
_(Liste e defina siglas, termos técnicos e nomenclaturas utilizadas no projeto.)_

## 1.2 Contexto e Motivação
_(Descreva o contexto do parceiro, o problema identificado e a motivação para o desenvolvimento da solução.)_

## 1.3 Objetivo
_(Apresente o objetivo geral e os objetivos específicos do projeto.)_



# D. Volumes – Indicação dos volumes associados ao sistema e pontos de vulnerabilidade

O sistema de gestão de portfólio do PMO do Metrô-SP reúne informações sobre todos os programas e projetos da empresa, incluindo dados de acompanhamento, cronogramas, relatórios e mapas de benefícios.  
Esses projetos envolvem diferentes áreas, como expansão, revitalização, segurança e eficiência energética.

As informações são atualizadas e consolidadas mensalmente, semestralmente e anualmente, servindo de base para relatórios apresentados à diretoria e à presidência.  

Atualmente, as atividades são realizadas em um ambiente composto por ferramentas do ecossistema Microsoft, como:
- SharePoint
- Power BI
- Power Automate
- Miro
- Excel
- Word
- PowerPoint

As listas do SharePoint são usadas como base de dados e alimentam os relatórios do Power BI, que realizam atualizações automáticas diárias.  
Mesmo com essa estrutura, grande parte do trabalho ainda é feita manualmente, o que gera vulnerabilidades e dificulta o controle das informações.

---

## Principais pontos de vulnerabilidade

### Acesso e controle de permissões
Os grupos de acesso no SharePoint são criados manualmente, e o controle entre os diferentes níveis de PMO é feito por fluxos no Power Automate.  
Não existe um sistema automático que defina quem pode ver, editar ou excluir arquivos conforme o cargo ou o portfólio.  
Assim, qualquer pessoa com acesso pode visualizar, alterar ou até apagar informações, o que deixa o ambiente vulnerável e sem segurança adequada.

---

### Falta de padronização nos cronogramas e relatórios
Cada líder de projeto utiliza formatos diferentes para montar seus cronogramas e relatórios.  
Alguns utilizam o MS Project, outros o Excel, e os relatórios são feitos em PowerPoint (mensais) ou Word (anuais).  
Essa falta de padrão dificulta a consolidação dos dados e o acompanhamento uniforme dos resultados.

---

### Dependência de preenchimentos manuais
O status dos projetos, os riscos e os avanços são atualizados manualmente nas listas do SharePoint.  
Como não há integração direta com os cronogramas, as equipes precisam digitar as informações mensalmente, o que aumenta o risco de erro e retrabalho.

---

### Falta de rastreabilidade e histórico de alterações
O sistema não registra quem alterou um arquivo, nem quando ou o que foi modificado.  
Sem esse controle, é impossível rastrear a origem das mudanças, o que compromete a confiabilidade e a transparência dos dados.

---

### Integração limitada entre ferramentas
O Power BI lê os dados das listas do SharePoint, mas a alocação de usuários e permissões ainda é feita manualmente.  
Além disso, o Miro, utilizado para montar o mapa de benefícios, não se conecta diretamente às bases de dados estruturadas, o que dificulta converter o conteúdo visual em informações analisáveis.

---

### Dificuldade em medir os benefícios dos projetos
Os benefícios de cada projeto, como economia de energia ou aumento da eficiência operacional, são definidos de forma colaborativa, mas sem um formato padronizado.  
Muitos projetos não possuem uma data de início, um valor associado ou um método claro de medição, o que dificulta avaliar se o benefício realmente foi alcançado.

---

### Risco de inconsistência entre o planejado e o realizado
Em diversos casos, os resultados esperados nos projetos não são atingidos dentro do prazo ou no nível previsto.  
Como o acompanhamento depende de atualizações manuais, é comum haver diferenças entre o planejado e o realizado, reduzindo a confiabilidade das análises e relatórios.

---

## Conclusão

O ambiente do PMO do Metrô-SP concentra uma grande quantidade de dados sobre projetos ativos, cronogramas, relatórios e indicadores estratégicos.  
Essas informações são revisadas mensalmente e consolidadas em relatórios que servem como base para a tomada de decisão da diretoria.  

No entanto, a falta de automação, padronização e controle de acesso torna o sistema atual vulnerável, com riscos de:
- Inconsistência de informações  
- Perda de dados  
- Exposição de informações sensíveis  
- Falta de segurança da informação  

Esses fatores evidenciam a necessidade de evolução arquitetural e automatização dos processos do PMO, garantindo segurança, integridade e governança dos dados de forma estruturada e sustentável.


---

# 2. Descrição do Sistema Atual

## 2.1 Visão Geral e Contexto de Negócio
_(Descreva o sistema atual sob a ótica arquitetural e de negócio, destacando seus pontos fortes e oportunidades de melhoria.)_

### Business Drivers e Finalidade Baseada em Dados
- **Setor de aplicação:** _(Informe o(s) setor(es) ou domínio(s) de atuação do sistema.)_
- **Adição de valor:** _(Explique como o sistema agrega valor ao negócio ou aos usuários.)_
- **Processos de negócio e fluxos críticos suportados:**  
  _(Descreva os fluxos de negócio suportados e o papel do sistema nesses fluxos. Inclua diagramas, fluxogramas ou tabelas se necessário.)_
- **Volumes operacionais:**  
  _(Informe dados quantitativos como número de usuários, transações, registros, incidentes ou falhas relevantes.)_
- **Estratégias de crescimento:**  
  _(Explique planos ou estratégias de evolução do sistema frente aos desafios identificados.)_

---

## 2.2 Riscos e Oportunidades
_(Identifique riscos e oportunidades associados ao sistema atual, considerando aspectos técnicos, de negócio e legais.)_

### Matriz de Riscos
_(Insira aqui uma tabela com probabilidade × impacto dos riscos identificados.)_

### Riscos ligados ao sistema
_(Liste vulnerabilidades técnicas, de negócio ou de conformidade legal observadas no sistema.)_

### Oportunidades de melhoria dos SLAs
_(Descreva possibilidades de aprimorar níveis de serviço, incluindo segurança, disponibilidade, desempenho e tolerância a falhas.)_

---

# 3. Visão de Modelo Comportamental (Simulação do Sistema Atual)

Esta seção deve apresentar a **modelagem comportamental** do sistema atual e os **experimentos de simulação** realizados para observar seu comportamento frente a cenários críticos, especialmente aqueles relacionados a **Requisitos Não Funcionais (RNFs)**, como desempenho, segurança, privacidade e tolerância a falhas.

---

## 3.1 Estrutura Estática do Modelo
_(Apresente os elementos e parâmetros da simulação, evidenciando como o modelo representa o comportamento do sistema atual.)_

- **Elementos do sistema envolvidos nos RNFs selecionados:**  
  _(Liste os componentes, módulos, serviços ou processos do sistema que serão considerados na simulação, e associe-os aos RNFs analisados.)_

- **Estrutura e conexões entre os elementos:**  
  _(Descreva as relações entre os componentes simulados e justifique a escolha dos parâmetros de simulação. Pode incluir diagramas, fluxos de dados, filas, threads e elementos paralelos de processamento.)_

---

## 3.2 Modelagem Comportamental e Simulação dos RNFs
_(Descreva os cenários de simulação definidos, os dados utilizados, as execuções realizadas e os resultados obtidos.)_

- **Cenários de simulação:** _(Liste os cenários e parâmetros simulados.)_  
- **Dados e evidências:** _(Apresente os registros de simulação e as métricas observadas.)_

---

## 3.3 Consolidação dos Resultados da Simulação
_(Apresente uma análise integrada dos resultados obtidos nas simulações, destacando os principais achados e implicações para a arquitetura do sistema.)_

---

# 4. Arquitetura do Sistema Novo – Especificação de Requisitos

Esta seção descreve a **evolução do sistema** a partir da análise do estado atual, detalhando os **requisitos funcionais e não funcionais** (com base nas normas ISO/IEC 25010 e ISO/IEC 10746).  
O objetivo é evidenciar as melhorias esperadas no sistema novo, considerando **usabilidade, desempenho, segurança, confiabilidade e tolerância a falhas**.

---

## 4.1 Requisitos Não Funcionais do Sistema Novo
_(Mapeie os requisitos não funcionais priorizados para orientar o desenvolvimento do novo sistema.)_

- **Requisitos vulneráveis no sistema atual:** _(Liste e descreva sucintamente os RNFs com fragilidades observadas.)_  
- **Seleção dos RNFs críticos (2 a 4):** _(Justifique a escolha dos RNFs que terão foco no projeto, relacionando-os às estratégias do negócio e aos riscos identificados.)_

---

## 4.2 Justificativas e Melhorias Esperadas
_(Apresente a argumentação técnica e de negócio para os RNFs selecionados, evidenciando os ganhos projetados para o novo sistema.)_

- **Controle de riscos e mitigação:** _(Explique como o novo sistema corrige os problemas identificados no atual.)_  
- **Melhorias em usabilidade e experiência:** _(Descreva ganhos esperados de eficiência e confiabilidade.)_  
- **Indicadores e evidências de melhoria:** _(Liste métricas que poderão comprovar os resultados esperados.)_

---

## 4.3 Consolidação dos Requisitos e Diretrizes para a Nova Arquitetura
_(Sintetize os requisitos funcionais e não funcionais que nortearão o projeto da nova arquitetura.)_

---

# 5. Avaliação dos Mecanismos Utilizados no Sistema Atual (Diagnóstico ATAM)

Esta seção detalha os **mecanismos e componentes arquiteturais** do sistema atual que justificam as **limitações e vulnerabilidades** observadas nos RNFs.  
O objetivo é compreender **as causas dos defeitos** e construir a base para propor **táticas e soluções evolutivas**.

---

## 5.1 Revisão do Mapa de RNFs e Vulnerabilidades
_(Apresente a consolidação dos RNFs analisados no sistema atual, destacando vulnerabilidades e controles existentes.)_

---

## 5.2 Táticas Arquiteturais e Componentes Adotados
_(Descreva os componentes e táticas arquiteturais implementadas para monitorar, atender e recuperar os RNFs.)_

---

## 5.3 Análise de Causas e Impactos
_(Apresente uma análise integrada das causas das vulnerabilidades encontradas e seus impactos sobre o negócio e o desempenho do sistema.)_

---

# 6. Especificação da Solução Técnica do Sistema Novo

_(Descreva como a nova arquitetura elimina as vulnerabilidades e implementa melhorias técnicas e de negócio.)_

---

## 6.1 Revisão do Mapa de RNFs do Sistema Novo
_(Consolide os RNFs aprimorados, detalhando entradas, saídas e controles planejados.)_

---

## 6.2 Táticas Arquiteturais e Componentes Adotados
_(Apresente as táticas e os componentes técnicos que garantem o atendimento dos RNFs.)_

---

## 6.3 Justificativas Arquiteturais e Racional das Decisões
_(Relacione decisões arquiteturais às vulnerabilidades anteriores e às metas de negócio.)_

---

## 6.4 Consolidação Técnica da Solução
_(Sintetize as decisões e seus impactos sobre a qualidade do sistema.)_

---

# 7. Simulação do Sistema Novo
_(Apresente a simulação comparativa entre o sistema atual e o sistema novo, evidenciando as melhorias obtidas nos RNFs selecionados.)_

---

# 8. Implementação dos Mecanismos Arquiteturais
_(Descreva brevemente a implementação prática das táticas e componentes arquiteturais definidos.)_

---

## 8.1 Testes e Validação dos Mecanismos
_(Resuma os testes automatizados criados para validar os mecanismos implementados e indique onde estão localizados no repositório.)_

---

# 9. Revisão do Modelo de Simulação do Sistema Novo
_(Apresente a revisão do modelo de simulação e a comparação entre os resultados do sistema atual e do novo, incluindo condições normais, de exceção e de limite.)_

---

# 10. Ajustes na Implementação
_(Liste os ajustes realizados após os testes, indicando melhorias, critérios de aceitação e evidências no repositório.)_

---

# 11. Evidências de Testes Não Funcionais
_(Apresente os resultados e análises dos testes automatizados não funcionais realizados após os ajustes de implementação.)_

---

# 12. Medição e Avaliação do Sistema Novo
_(Descreva como as medições estruturais e comportamentais comprovam o aprimoramento arquitetural obtido.)_

---

# 13. Tradeoffs Arquiteturais
_(Analise os ganhos e perdas resultantes das decisões arquiteturais e o impacto sobre os requisitos não funcionais e o negócio.)_

---

# 14. [A construir]
_(As próximas seções serão adicionadas conforme os artefatos da Sprint 5 forem definidos.)_

# Referências
_conteúdo_

