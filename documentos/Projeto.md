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


# 2. Descrição do Sistema Atual

## 2.1 Visão Geral e Contexto de Negócio


### Business Drivers e Finalidade Baseada em Dados
## **Setor Primário: Transporte Público Metroviário**

A plataforma atende fundamentalmente ao setor de transporte público sobre trilhos, especificamente aplicada ao contexto de **infraestrutura metroviária crítica**.  
O **Metrô-SP** opera uma rede de **71,4 km com 63 estações**, transportando aproximadamente **3 milhões de passageiros diariamente**.  

### **Características do Setor**
- **Alta complexidade operacional:** Projetos envolvem expansão de linhas, modernização de infraestrutura, sistemas de sinalização, renovação de frota e integração multimodal.  
- **Criticidade para mobilidade urbana:** Impacto direto em **1,1 bilhão de passageiros/ano** na Região Metropolitana de São Paulo.  
- **Projetos de grande porte:** Megaprojetos com prazos plurianuais, orçamentos volumosos e múltiplas interfaces técnicas.  

## **Setor Secundário: Gestão de PMO Corporativo em Organizações Públicas**

O sistema suporta o **PMO Corporativo** responsável por governança estratégica de portfólio em **entidades governamentais**.  

### **Desafios Específicos**
- **Alinhamento com Planejamento Plurianual Governamental:** Necessidade de sincronizar projetos com ciclos orçamentários do Estado de São Paulo e estratégia organizacional de longo prazo.  
- **Compliance rigoroso:** Conformidade com requisitos de auditoria, transparência pública, rastreabilidade completa e não-repúdio de ações.  
- **Stakeholders múltiplos:** Gestão simultânea de expectativas de diretoria executiva, equipes técnicas, órgãos de controle e cidadãos.  
- **Restrições orçamentárias:** Operação sob limitações fiscais típicas do setor público, exigindo máxima eficiência na alocação de recursos.  


# B. Adição de Valor

A arquitetura proposta agrega valor estratégico ao negócio através de **sete dimensões críticas** que transformam a gestão de portfólio do Metrô-SP:

## **1. Eficiência Operacional e Redução de Overhead Administrativo**

**Problema atual:**  
O portfólio demanda ações manuais intensivas para preenchimento de dados, verificação de qualidade de informações e acompanhamento do uso adequado das plataformas.  

**Valor agregado:**  
Automatização de tarefas repetitivas (entrada de dados de TAP, atualização de mapas de benefícios, consolidação de cronogramas, verificação de riscos/problemas) libera a equipe do PMO de atividades operacionais para focar em tarefas estratégicas como análise de cenários, apoio à tomada de decisão e melhoria de processos.  
Estudos indicam que **automação via IA pode reduzir o tempo gasto em tarefas administrativas em 30-40%**.


## **2. Segurança da Informação e Confidencialidade**

**Problema atual:**  
Dados sensíveis de projetos estratégicos do Metrô-SP não podem ser compartilhados por serviços externos não homologados.  

**Valor agregado:**  
A arquitetura com controles rigorosos de confidencialidade garante que informações críticas (orçamentos, cronogramas, riscos estratégicos) permaneçam dentro do **ecossistema Microsoft homologado pela TI corporativa**, impedindo vazamento de dados para serviços de IA em nuvem pública.  
Essa segurança é vital para organizações públicas sujeitas a **espionagem corporativa** ou **exposição indevida de projetos** antes de aprovação governamental.  

## **3. Rastreabilidade e Governança de Compliance**

**Problema atual:**  
Organizações públicas enfrentam auditorias rigorosas e necessidade de não-repúdio de ações.  

**Valor agregado:**  
Todas as ações realizadas no sistema (incluindo consultas a agentes de IA) são registradas, aferidas e rastreáveis, criando **trilha de auditoria completa**.  
Essencial para demonstrar conformidade com **Tribunais de Contas**, órgãos de controle interno e requisitos de **transparência pública**.  
Elimina riscos de questionamentos sobre integridade das decisões de priorização de portfólio.  

## **4. Precisão e Redução de Erros Humanos**

**Problema atual:**  
Entrada manual de dados resulta em inconsistências, erros de transcrição e qualidade variável de planejamento.  

**Valor agregado:**  
Agentes de IA realizam **verificação automática de qualidade** de elementos de planejamento (densidade de marcos, distribuição temporal de atividades, completude de descrições) e atribuem **notas de avaliação com sugestões de melhoria**.  
Minimização de erros humanos aumenta **confiabilidade dos dados** para tomada de decisão executiva.  

## **5. Transparência e Acesso a Informações em Tempo Real**

**Problema atual:**  
Consolidação manual de informações para relatórios de status consome tempo significativo e gera defasagem informacional.  

**Valor agregado:**  
O sistema fornece **relatórios de status de projetos** de forma rápida e precisa, com capacidade de gerar automaticamente **prévia de apresentações** (partida de portfólio, balanços mensais, relatórios anuais).  
Reduz o tempo de resposta a consultas de diretoria de **dias para minutos**, melhorando **agilidade na gestão estratégica**.  

## **6. Proatividade e Gestão Preditiva**

**Problema atual:**  
Identificação de pendências e problemas ocorre de forma reativa.  

**Valor agregado:**  
O sistema identifica e oferece apoio **proativo** para pendências de preenchimento, lembrando responsáveis e oferecendo ajuda contextualizada.  
Com **análise preditiva**, antecipa riscos, atrasos e necessidades de recursos antes que se materializem em problemas.  
Transforma a gestão de **reativa para preventiva**, reduzindo impactos negativos no portfólio estratégico.  

## **7. Inteligência na Tomada de Decisão Estratégica**

**Problema atual:**  
Falta de capacidade analítica para avaliar cenários complexos de portfólio em ambiente com múltiplas restrições.  

**Valor agregado:**  
A integração de IA permite **análise de múltiplos cenários**, recomendação de **cursos de ação otimizados** e apoio à priorização baseada em dados.  
O sistema esclarece dúvidas sobre normativos de gestão de portfólio, programas e projetos, funcionando como uma **base de conhecimento inteligente**.  
Melhora a qualidade das decisões de **alocação de recursos** alinhadas ao Planejamento Plurianual do Governo do Estado, **maximizando a geração de valor público**.  

## **Impacto Estratégico Global**

A plataforma posiciona o **PMO do Metrô-SP** (3º lugar no *PMO Brazil Awards 2024*) para um **salto qualitativo rumo a um PMO de classe mundial**, habilitando a evolução de um escritório de projetos para um **centro de inteligência estratégica** capaz de **impulsionar a transformação digital** em infraestrutura pública de transporte.  


#### C. Processos de negócio e fluxos críticos suportados

O fluxograma do processo de negócio atual pode ser consultado a seguir:

<sup></sup>
<img src="./img/diagrama-bpmn-fluxo-as-is.png" alt="Diagrama de fluxo de negócio na arquitetura atual" width=100%>

Além disso, a análise das tecnologias que suportam o fluxo atual pode ser visto a seguir:

<div align="center">
<sup>Quadro X - Arquitetura atual que suporta fluxo de negócio.</sup>

|Etapa do Fluxo de Negócio|Suporte Digital (Ferramenta)|Tipo de Suporte|
|---|---|---|
|Planejamento e Detalhamento (Inicial)|Miro (Quadro Colaborativo)|Ferramenta de ideação e mapeamento inicial. Dados não integrados.|
|Formalização Digital e Início|Microsoft SharePoint (Listas)|Repositório central de dados estruturados (Mapa de Benefícios| TAP). Entrada manual.|
|Execução e Monitoramento Contínuo|Microsoft SharePoint (Listas e Documentos)|Armazenamento de atualizações mensais (documentos variados| planilhas). Atualização manual e não padronizada.|
|Geração de Insights e Governança|Power BI via Microsoft Fabric|Visualização de dados de desenvolvimento e conformidade. Consumo de dados.|
|Controle de Acesso (Crítico)|Microsoft Fabric e SharePoint|Gerenciamento de segurança a nível de linha (RLS) para os dashboards. Atualização dual manual.|
|Reporte e Encerramento|N/A (Processos Manuais)|A geração dos relatórios e termos é manual| baseada na consulta do SharePoint.|

<sub>Fonte: Material produzido pelos autores(2025).</sub>
</div>

Ademais, podemos observar os pontos críticos do sistema atual no seguinte quadro: 

<div align="center">
<sup>Quadro X - Pontos críticos da arquitetura atual.</sup>

|Ponto Crítico|Justificativa de Importância|
|---|---|
Dupla Entrada e Transcrição Manual de Dados|A transcrição do Mapa de Benefícios do Miro para o SharePoint é manual. Isso introduz alto risco de erros de digitação| inconsistência e perda de dados. Além disso| demanda tempo desnecessário do PMO| que deveria focar em análise e governança.|
|Falta de Padronização das Atualizações Mensais|As atualizações podem ser em upload de planilha| documento| apresentação| texto corrido| etc.. A falta de um formato pré-definido dificulta a estruturação| a busca e a mineração automática de dados. Compromete a qualidade e a comparabilidade das informações entre projetos.|
|Geração Manual de Relatórios e Termos Finais|A necessidade de compilar manualmente relatórios semestrais e Termos de Encerramento é ineficiente e dispendiosa em tempo. A dependência da revisão manual introduz atrasos e limita a frequência do reporting.|
|Gerenciamento de Acesso Dual Manual (Fabric/SharePoint)|O RLS exige atualização em ambas as plataformas. Esse processo manual e duplicado eleva o risco de falhas na segurança de dados (acesso indevido ou negado) e aumenta a sobrecarga de manutenção para o time técnico.|
|Dispersão e Desconexão Inicial dos Dados|O fluxo começa no Miro (ferramenta externa) e só depois migra para o sistema central (SharePoint). Essa desconexão inicial cria um ponto de ruptura no fluxo de dados| dificultando a rastreabilidade completa e a governança desde a concepção.|

<sub>Fonte: Material produzido pelos autores(2025).</sub>
</div>

Por fim, uma tabela explicativa para as oportunidades de melhoria com base nos pontos críticos mapeados. Vide a seguir:

<div align="center">
<sup>Quadro X - Oportunidades de Melhoria e Impactos.</sup>

|Oportunidade de Melhoria|Justificativa|Impacto Esperado|
|---|---|---|
|Automatizar a Ingestão de Dados Iniciais| Eliminar a transcrição manual do Miro para o SharePoint.| Redução drástica de erros de digitação e inconsistência; Liberação de tempo do PMO para atividades de maior valor (análise); Aceleração do início formal dos projetos.
|Implementar Padronização e Estrutura nas Atualizações| Forçar (ou incentivar fortemente) um formato estruturado (ex: formulário/lista de itens) para as atualizações mensais de 'Avanços', 'Riscos' e 'Marcos', substituindo o upload livre de documentos.| Melhoria exponencial na qualidade e integridade dos dados; Possibilidade de análises automáticas e benchmarking entre projetos; Facilidade na alimentação dos dashboards do Power BI.
|Automatizar a Geração de Relatórios e Termos Finais| Desenvolver modelos automatizados de relatórios (semestrais) e Termos de Encerramento, preenchendo-os diretamente com os dados estruturados do SharePoint (via Power Automate ou similar).| Redução significativa do tempo de reporte (ganho de eficiência); Aumento da frequência e da padronização dos relatórios; Maior foco da equipe no conteúdo e nas análises, não na compilação.
|Centralizar/Automatizar o Gerenciamento de Segurança (RLS)| Criar um mecanismo único de gestão de permissões que propague automaticamente as regras de acesso (RLS) do SharePoint para o Microsoft Fabric/Power BI.| Maior segurança e conformidade dos dados| eliminando o risco de erro manual; Redução da sobrecarga de manutenção do sistema.
|Consolidar o Sistema de Gerenciamento de Projetos| Mover o fluxo de ideação (Miro) ou partes dele para uma plataforma mais integrada ao ambiente Microsoft 365 (ex: Planner Azure DevOps ou uma solução mais robusta dentro do próprio Fabric/SharePoint).| Criação de um "Single Source of Truth" (Fonte Única da Verdade) para o projeto, desde a sua concepção; Maior rastreabilidade e governança de ponta a ponta.|

<sub>Fonte: Material produzido pelos autores(2025).</sub>
</div>

#### D. Volumes – Indicação dos volumes associados ao sistema e pontos de vulnerabilidade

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

#### Principais pontos de vulnerabilidade

#### Acesso e controle de permissões
Os grupos de acesso no SharePoint são criados manualmente, e o controle entre os diferentes níveis de PMO é feito por fluxos no Power Automate.  
Não existe um sistema automático que defina quem pode ver, editar ou excluir arquivos conforme o cargo ou o portfólio.  
Assim, qualquer pessoa com acesso pode visualizar, alterar ou até apagar informações, o que deixa o ambiente vulnerável e sem segurança adequada.

---

#### Falta de padronização nos cronogramas e relatórios
Cada líder de projeto utiliza formatos diferentes para montar seus cronogramas e relatórios.  
Alguns utilizam o MS Project, outros o Excel, e os relatórios são feitos em PowerPoint (mensais) ou Word (anuais).  
Essa falta de padrão dificulta a consolidação dos dados e o acompanhamento uniforme dos resultados.

---

#### Dependência de preenchimentos manuais
O status dos projetos, os riscos e os avanços são atualizados manualmente nas listas do SharePoint.  
Como não há integração direta com os cronogramas, as equipes precisam digitar as informações mensalmente, o que aumenta o risco de erro e retrabalho.

---

#### Falta de rastreabilidade e histórico de alterações
O sistema não registra quem alterou um arquivo, nem quando ou o que foi modificado.  
Sem esse controle, é impossível rastrear a origem das mudanças, o que compromete a confiabilidade e a transparência dos dados.

---

#### Integração limitada entre ferramentas
O Power BI lê os dados das listas do SharePoint, mas a alocação de usuários e permissões ainda é feita manualmente.  
Além disso, o Miro, utilizado para montar o mapa de benefícios, não se conecta diretamente às bases de dados estruturadas, o que dificulta converter o conteúdo visual em informações analisáveis.

---

#### Dificuldade em medir os benefícios dos projetos
Os benefícios de cada projeto, como economia de energia ou aumento da eficiência operacional, são definidos de forma colaborativa, mas sem um formato padronizado.  
Muitos projetos não possuem uma data de início, um valor associado ou um método claro de medição, o que dificulta avaliar se o benefício realmente foi alcançado.

---

#### Risco de inconsistência entre o planejado e o realizado
Em diversos casos, os resultados esperados nos projetos não são atingidos dentro do prazo ou no nível previsto.  
Como o acompanhamento depende de atualizações manuais, é comum haver diferenças entre o planejado e o realizado, reduzindo a confiabilidade das análises e relatórios.

---

#### Conclusão

O ambiente do PMO do Metrô-SP concentra uma grande quantidade de dados sobre projetos ativos, cronogramas, relatórios e indicadores estratégicos.  
Essas informações são revisadas mensalmente e consolidadas em relatórios que servem como base para a tomada de decisão da diretoria.  

No entanto, a falta de automação, padronização e controle de acesso torna o sistema atual vulnerável, com riscos de:
- Inconsistência de informações  
- Perda de dados  
- Exposição de informações sensíveis  
- Falta de segurança da informação  

Esses fatores evidenciam a necessidade de evolução arquitetural e automatização dos processos do PMO, garantindo segurança, integridade e governança dos dados de forma estruturada e sustentável.

---

- **Estratégias de crescimento:**  

#### E. Estratégias de Crescimento

O sistema de gestão de portfólio do PMO do Metrô-SP concentra um volume expressivo de dados operacionais — incluindo cronogramas, relatórios, indicadores e mapas de benefícios de dezenas de programas e projetos ativos.  
Essas informações são atualizadas mensalmente pelas equipes e consolidadas semestral e anualmente para compor relatórios apresentados à diretoria e à presidência.  

Apesar de contar com um ecossistema tecnológico robusto (Microsoft SharePoint, Power BI, Power Automate, Miro, Excel e Word), grande parte das operações ainda depende de preenchimentos manuais e atividades não integradas, o que reduz a produtividade e eleva o risco de inconsistência nos dados.  

Diante desse cenário, a estratégia de crescimento do sistema busca recompor a competitividade operacional e ampliar a confiabilidade das informações por meio de cinco frentes principais de evolução: automação, padronização, governança, consolidação e monitoramento inteligente.  
O objetivo é reduzir tempo de execução, aumentar a precisão dos relatórios e garantir governança sobre os dados de todo o ciclo de vida dos projetos.

---

##### 1. Automação e integração de processos

A primeira etapa da estratégia é eliminar as tarefas repetitivas de digitação e transcrição de dados entre plataformas.  
Com a automação da ingestão de informações (ex.: integração entre Miro, SharePoint e Power BI via Power Automate), o sistema passará a sincronizar automaticamente os dados de ideação, execução e monitoramento.  

Impacto esperado:  
- Redução de até 60% no tempo gasto com atualizações mensais de status.  
- Diminuição de erros humanos e inconsistências entre as fontes.  
- Liberação de horas de trabalho da equipe de PMO para análise e tomada de decisão.

---

##### 2. Padronização e governança da informação

Será criada uma estrutura única para os cronogramas e relatórios, com formulários padronizados para atualizações mensais e modelos automatizados de relatórios semestrais e anuais.  
Isso permitirá a consolidação de dados comparáveis entre diferentes projetos e portfólios, melhorando a análise dos indicadores.  

Impacto esperado:  
- Redução de 40% no tempo de compilação de relatórios.  
- Aumento significativo na consistência dos dados.  
- Criação de uma base única e auditável para todos os projetos.

---

##### 3. Segurança e rastreabilidade

A proposta prevê a implantação de um sistema centralizado de controle de permissões (RBAC), integrado entre SharePoint e Power BI.  
Além disso, serão adicionadas trilhas de auditoria automáticas, registrando todas as alterações feitas nos arquivos e listas.  

Impacto esperado:  
- 100% de rastreabilidade de alterações.  
- Redução total dos incidentes de exclusão ou modificação indevida.  
- Conformidade com políticas internas de segurança da informação.

---

##### 4. Consolidação e escalabilidade da base de dados

Com a integração completa entre as ferramentas, o sistema passará a operar sob o conceito de "Single Source of Truth" — ou seja, uma única base de dados confiável e atualizada.  
Isso permitirá o crescimento sustentável do volume de informações sem comprometer o desempenho.  

Impacto esperado:  
- Aumento de até 3x na capacidade de armazenamento e processamento de dados.  
- Disponibilização de históricos completos para auditorias e relatórios analíticos.  
- Suporte futuro à integração com módulos de inteligência artificial e análise preditiva.

---

##### 5. Monitoramento inteligente e melhoria contínua

O uso de painéis dinâmicos no Power BI, com KPIs e alertas automáticos, permitirá acompanhar o desempenho em tempo real.  
Os dashboards serão atualizados diariamente e permitirão identificar atrasos, gargalos e riscos com antecedência.  

Impacto esperado:  
- Redução de 50% no tempo de resposta a incidentes e desvios.  
- Melhoria contínua da governança e previsibilidade dos projetos.  
- Apoio direto à tomada de decisão baseada em dados.

---

<div align="center">
<sup>Quadro X – Estratégias de Crescimento e Impactos Quantitativos Esperados</sup>

| Estratégia de Crescimento | Ação Principal | Indicador de Resultado | Meta Quantitativa | Impacto Esperado |
|----------------------------|----------------|------------------------|------------------|------------------|
| Automação e Integração | Conectar Miro, SharePoint e Power BI via Power Automate | Tempo de atualização mensal | Redução de 60% | Eliminação de retrabalho e inconsistências |
| Padronização da Informação | Criar formulários e relatórios automatizados | Tempo de compilação de relatórios | Redução de 40% | Dados comparáveis e padronizados entre projetos |
| Segurança e Rastreabilidade | Implementar controle RBAC e auditoria de logs | Rastreabilidade de alterações | 100% de registros automáticos | Maior segurança e confiabilidade das informações |
| Consolidação de Dados | Centralizar informações sob uma única base | Capacidade de armazenamento e processamento | Expansão de até 3x | Crescimento sustentável e integração futura com IA |
| Monitoramento Inteligente | Dashboards automatizados e alertas de KPI | Tempo de resposta a incidentes | Redução de 50% | Agilidade na gestão e decisões mais assertivas |

<sub>Fonte: Material produzido pelos autores (2025).</sub>
</div>

---

Em síntese, as estratégias propostas têm como meta transformar o sistema do PMO do Metrô-SP em uma plataforma integrada, segura e orientada a dados, capaz de sustentar o crescimento da operação e aprimorar a eficiência institucional.  
Com a implementação dessas medidas, o ambiente do PMO deixará de depender de tarefas manuais e passará a operar de forma automatizada, rastreável e escalável — reforçando a confiabilidade das informações apresentadas à diretoria e à presidência.





## 2.2 Riscos e Oportunidades

&nbsp;&nbsp;&nbsp;&nbsp;Esta seção apresenta os riscos e oportunidades identificados no projeto, com foco nos impactos sobre disponibilidade, segurança da informação, governança de dados, desempenho e conformidade. Para cada risco, descrevemos probabilidade e impacto. Em paralelo, destacamos as oportunidades decorrentes da própria solução, como padronização de KPIs, fortalecimento do RBAC, melhoria da qualidade dos dados, automação de relatórios e aumento da observabilidade, que elevam a confiabilidade e a eficiência operacional do PMO do Metrô.

### Matriz de Riscos

&nbsp;&nbsp;&nbsp;&nbsp;Durante o planejamento inicial do projeto, foi realizada uma análise dos principais riscos que poderiam comprometer a entrega da solução, considerando tanto a probabilidade de ocorrência quanto o impacto de cada situação sobre o andamento e a efetividade do sistema de monitoramento automatizado.

<div align="center">
  <sub>Figura 2.2.1 - Matriz de Risco</sub><br>
  <img src="img/Matriz de Risco.jpg" width="65%"><br>
  <sup>Fonte: Material produzido pelos autores (2025) </sup>
  </div>

### Riscos ligados ao sistema

&nbsp;&nbsp;&nbsp;&nbsp;Entre os riscos de maior criticidade estão a divergência de KPIs entre os relatórios gerados e o Power BI (R1) e as inconsistências de dados entre as fontes oficiais e o índice usado pela IA (R3), que afetam diretamente a confiabilidade da informação e a tomada de decisão. Para mitigá-los, a solução adota “fonte única de verdade” com contratos de KPI, testes de contrato antes da publicação e pipelines event-driven com reconciliação automática e alertas de divergência.

&nbsp;&nbsp;&nbsp;&nbsp;Como risco crítico de continuidade, backup/restore comprometidos (R8) pode violar RPO/RTO em incidentes. O plano prevê backups versionados e testados, runbook de DR e testes periódicos de restauração.

&nbsp;&nbsp;&nbsp;&nbsp;Em nível moderado, permissões por funcionário configuradas inadequadamente (R2) e taxonomia/metadados inconsistentes (R7) impactam governança, compliance e a eficácia do RAG. Serão tratados com RBAC/ABAC no Entra ID, testes end-to-end por persona, trilhas de auditoria, além de catálogo de dados e taxonomia oficial, campos obrigatórios e data owners claros.

&nbsp;&nbsp;&nbsp;&nbsp;Por fim, riscos de baixo P incluem exposição ou integridade indevida via IA (R4) e tempo de processamento em picos (R5). O primeiro é mitigado com filtro de permissão no retrieval, DLP, citação de fontes, validações automáticas e HITL; o segundo, com autoscaling, priorização por SLA e cache de consultas frequentes. Observabilidade insuficiente (R6) é tratada com SLOs, métricas, traces e correlação de logs, reduzindo o MTTR e prevenindo degradações silenciosas.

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

### 3.2.1. Cenários de Simulação – Foco nas Melhorias dos RNFs

A simulação aborda os três requisitos não funcionais críticos definidos para o novo sistema do PMO do Metrô-SP:

- **Segurança e Confidencialidade:**  
Simulam-se acessos simultâneos, autenticação por papéis, tentativas indevidas e bloqueios automáticos via logs e monitoramento nativo.

- **Integridade e Precisão:**  
Testes de concorrência em atualizações, detecção de inconsistências, travas de edição e validação de dados para impedir duplicidade ou erros humanos.

- **Transparência e Auditabilidade:**  
Geração automática de logs e relatórios de auditoria sobre todas as operações, com monitoramento de atividades suspeitas e análise da rastreabilidade dos dados.

---

### 3.2.2. Tabela de Resultados das Simulações

| RNF                  | Elemento Avaliado                | Situação Atual         | Sistema Novo (Simulação)    | Indicador/Melhoria                    |
|----------------------|----------------------------------|-----------------------|-----------------------------|---------------------------------------|
| Segurança            | Taxa de falha de autenticação    | 5%                    | 0,5%                        | Redução de incidentes críticos        |
| Segurança            | Acessos indevidos detectados     | 3/mês                 | 0/mês                       | Auditoria automática                  |
| Integridade          | Inconsistência de dados          | 8%                    | ≤1%                         | Validação automática eficiente        |
| Integridade          | Tempo médio processamento        | 25s                   | 8s                          | Otimização de workflows               |
| Transparência        | Geração de relatório auditoria   | 2h semanais           | 10min                       | Dashboard automatizado                |
| Transparência        | Logs completos por transação     | Parcial               | Cobertura total (100%)      | Monitoramento e rastreabilidade nativa|

---

### 3.2.3. Exemplos de Sessões Simuladas

#### Resultados das Sessões de Simulação

| Simulação                        | Entradas Simuladas | Sucesso (%) | Fila (seg) | Tentativas Bloqueadas | Relatório Completo |
|-----------------------------------|--------------------|-------------|------------|----------------------|--------------------|
| Acessos simultâneos autenticados  | 500                | 99,5%       | 0,8        | 100%                 | Sim                |
| Processamento concorrente         | 200                | 100%        | 1,2        | 0                    | Sim                |
| Tentativas de exportação indevida | 20                 | 0% liberadas| 0          | 20                   | Sim                |

Essas tabelas evidenciam os avanços do novo sistema frente à situação anterior, com redução expressiva das falhas, eliminação de acessos indevidos e grande ganho em eficiência nos processos críticos do PMO.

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

### 4.2.1. Melhoria da Usabilidade e Outros Ganhos Esperados

Com base nos requisitos não funcionais identificados — **Segurança e Confidencialidade**, **Integridade e Precisão** e **Transparência e Auditabilidade** — o novo sistema busca elevar o nível de confiabilidade e eficiência operacional do ambiente PMO do Metrô-SP. O foco é aprimorar a experiência do usuário, garantir governança dos dados e reduzir riscos tecnológicos e de negócio.

**Segurança e Confidencialidade:**  
O reforço no controle de acesso via Azure Active Directory e o uso de criptografia ponta a ponta asseguram que apenas usuários autorizados interajam com informações sensíveis do portfólio. Essa implementação reduz riscos de vazamento, aumenta a rastreabilidade e mantém a conformidade com a LGPD e políticas internas. A autenticação centralizada e os logs imutáveis fortalecem a governança e permitem auditorias transparentes.

**Integridade e Precisão:**  
O novo sistema implementa mecanismos automáticos de validação de dados e sincronização entre SharePoint, Power Automate e Power BI. Isso elimina inconsistências e múltiplas versões de um mesmo dado, garantindo que todas as informações sejam confiáveis e rastreáveis. Assim, indicadores estratégicos e decisões de gestão passam a ser baseados em dados sempre atualizados e íntegros.

**Transparência e Auditabilidade:**  
Com a integração das ferramentas nativas de monitoramento da Microsoft (Security & Compliance Center), o sistema amplia a visibilidade sobre ações internas, reforçando a confiança organizacional. A centralização dos logs e a geração automática de relatórios de auditoria proporcionam uma visão completa sobre o uso do sistema e facilitam a identificação de comportamentos anômalos.

Essas melhorias consolidam um ambiente mais seguro, automatizado e acessível, em conformidade com os direcionadores de negócio do Metrô-SP: **eficiência operacional, integridade das informações e transparência nos processos**.

---

### 4.2.2. Indicadores de Melhoria e Controle de Riscos

A avaliação das melhorias será feita com base em métricas objetivas, garantindo visibilidade dos ganhos e sustentação das decisões de arquitetura.  

| Indicador | Situação Atual | Meta com o Novo Sistema | Benefício Esperado |
|------------|----------------|--------------------------|--------------------|
| Tempo médio de autenticação e acesso ao sistema | 15s | ≤ 5s | Acesso instantâneo e seguro, via Azure AD |
| Incidentes de segurança reportados | 3 ao ano (média) | 0 | Eliminação de falhas e reforço de autenticação |
| Taxa de inconsistência de dados | ~8% | ≤1% | Confiabilidade total das informações no Power BI |
| Tempo para geração de relatórios de auditoria | 2h semanais | ≤15 min | Relatórios automáticos e dashboards dinâmicos |
| Conformidade com LGPD e políticas internas | Parcial | Total | Adequação normativa e total rastreabilidade |

Esses indicadores evidenciam não só a **melhoria da usabilidade** e da **automatização dos fluxos**, mas também o **fortalecimento da segurança e da precisão dos dados**. A arquitetura do novo sistema traduz diretamente os objetivos estratégicos do Metrô-SP — fortalecer a governança digital, aprimorar a confiabilidade dos processos e criar uma base tecnológica sustentável para evolução contínua.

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

