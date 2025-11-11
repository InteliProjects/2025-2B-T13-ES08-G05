<Table>
  <tr>
    <td><a href= "https://www.metro.sp.gov.br/"><img src="../documentos/img/logo-metrosp.png" alt="metro" border="0" width=350></td>
    <td>
      <a href= "https://www.inteli.edu.br/"><img src="../documentos/img/logo-Inteli.png" alt="Inteli - Instituto de Tecnologia e Liderança" border="0"></a>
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


# 1. Introdução

O projeto tem como objetivo propor a modernização do sistema de gestão de portfólio de projetos do PMO do Metrô de São Paulo, alinhando seus processos às melhores práticas de governança, automação e análise de dados dentro do ecossistema Microsoft 365.  

O Metrô-SP é uma das maiores empresas públicas de transporte do país e, como tal, gerencia um portfólio extenso e estratégico de projetos nas áreas de expansão, modernização, sustentabilidade, eficiência energética e infraestrutura.  
Esses projetos envolvem múltiplas áreas e níveis hierárquicos, exigindo controle rigoroso de informações, prazos, riscos e resultados.

Atualmente, o gerenciamento desse portfólio é realizado por meio de diversas ferramentas da Microsoft (SharePoint, Power BI, Excel, Word, Power Automate, Forms, entre outras). No entanto, o uso dessas plataformas ocorre de forma fragmentada, com grande dependência de atividades manuais, envio de planilhas por e-mail e consolidação manual de dados.  
Essa realidade gera retrabalho, inconsistências, falta de padronização e limita a capacidade de o PMO atuar de forma estratégica e orientada a dados.

Diante desse cenário, o projeto busca criar uma solução unificada, automatizada e segura, que permita integrar as informações do portfólio, padronizar relatórios e indicadores, e fortalecer a governança dos dados corporativos.  
A iniciativa está inserida no contexto de transformação digital do Metrô-SP, em linha com a missão de aumentar a eficiência operacional, a transparência e a confiabilidade das decisões gerenciais.

A solução proposta utiliza a arquitetura C4 como base conceitual, detalhando desde o contexto institucional (C1) até os componentes técnicos (C3). O projeto prioriza o uso de ferramentas já homologadas pela TI corporativa, garantindo aderência às normas de segurança, confidencialidade e compliance do Metrô-SP.  
Além disso, a arquitetura é pensada para ser escalável e adaptável, permitindo futuras integrações com sistemas de análise preditiva, automação de relatórios e inteligência artificial aplicada à gestão de portfólios.

Em suma, este projeto não se limita a propor uma melhoria tecnológica, mas sim uma reorganização completa da forma como o PMO do Metrô-SP coleta, trata e utiliza informações para gerir seus programas e projetos estratégicos.  
Com isso, pretende-se consolidar um ambiente digital integrado, eficiente e confiável, capaz de sustentar a evolução do Metrô-SP rumo a uma gestão pública mais moderna, transparente e orientada por evidências.


## 1.1 Termos e Abreviações

| Sigla / Termo | Definição |
|----------------|------------|
| PMO | Project Management Office – Escritório de Gerenciamento de Projetos do Metrô de São Paulo. |
| TAP | Termo de Abertura de Projeto – documento que formaliza o início de um projeto e define escopo, responsáveis e prazos. |
| KPI | Key Performance Indicator – Indicador-chave de desempenho utilizado para medir o progresso e os resultados dos projetos. |
| RLS | Row-Level Security – controle de segurança por linha utilizado no Power BI para restringir o acesso a dados conforme o perfil do usuário. |
| SSoT | Single Source of Truth – conceito que define uma única fonte confiável e centralizada de informações. |
| RBAC | Role-Based Access Control – modelo de controle de acesso baseado em papéis e funções organizacionais. |
| ABAC | Attribute-Based Access Control – modelo de controle de acesso baseado em atributos, como portfólio ou tipo de projeto. |
| Power BI | Ferramenta da Microsoft para criação de dashboards e relatórios interativos. |
| SharePoint | Plataforma da Microsoft usada para armazenamento, controle e versionamento de documentos e listas de dados. |
| Power Automate | Ferramenta de automação de processos da Microsoft 365 que permite a criação de fluxos automatizados. |
| Microsoft Fabric | Plataforma de dados e análises integrada que consolida dados corporativos para relatórios e governança. |
| Miro | Ferramenta colaborativa de mapeamento visual usada nas etapas iniciais de planejamento dos projetos. |



## 1.2 Contexto e Motivação

O Escritório de Projetos (PMO) do Metrô de São Paulo é responsável pela gestão estratégica e operacional de um portfólio composto por dezenas de projetos de expansão, modernização, infraestrutura, sustentabilidade e eficiência energética.  
Atualmente, a gestão desse portfólio é feita por meio de diversas ferramentas do ecossistema Microsoft 365 — como SharePoint, Power BI, Power Automate, Excel, Word, PowerPoint e Forms —, porém de forma pouco integrada.

Grande parte das informações é alimentada manualmente, e os processos de atualização, controle e consolidação dos dados ainda dependem de planilhas e e-mails. Isso gera retrabalho, falta de padronização e inconsistências entre relatórios e dashboards.  
A ausência de um sistema unificado também dificulta o controle de acesso, a rastreabilidade das alterações e a automação dos fluxos de aprovação, o que reduz a eficiência operacional e aumenta o risco de falhas.

Diante desse cenário, o Metrô-SP e o time de desenvolvimento do projeto identificaram a necessidade de modernizar a gestão do portfólio, criando uma arquitetura integrada, segura e automatizada dentro do ambiente Microsoft 365.  
A motivação principal é fortalecer a governança de dados e tornar o processo de acompanhamento de projetos mais ágil, transparente e confiável — alinhado às práticas de PMOs de classe mundial.

---

## 1.3 Objetivo

### Objetivo Geral  

Desenvolver uma solução integrada de gestão de portfólio para o PMO do Metrô-SP, baseada na plataforma Microsoft 365, que garanta automação dos fluxos, governança dos dados, rastreabilidade das informações e segurança de acesso.

### Objetivos Específicos

- Unificar as fontes de dados e centralizar o gerenciamento de informações dos projetos no SharePoint (Single Source of Truth).  
- Automatizar os processos de atualização de status, aprovação de TAPs e geração de relatórios com Power Automate.  
- Padronizar modelos de documentos, cronogramas e indicadores de desempenho para facilitar a consolidação de resultados.  
- Garantir controle de acesso seguro e auditável utilizando modelos RBAC e RLS integrados ao Azure AD e Power BI.  
- Melhorar a integridade e a qualidade dos dados por meio de validações automáticas e registros de versão.  
- Aumentar a transparência e a confiabilidade dos relatórios apresentados à diretoria, com dashboards dinâmicos e atualizados em tempo real.  
- Reduzir o tempo gasto em tarefas operacionais, permitindo que o PMO concentre esforços em análise e tomada de decisão estratégica.  

Em conjunto, esses objetivos visam transformar o PMO do Metrô-SP em uma estrutura digital mais eficiente, auditável e orientada a dados, contribuindo para a evolução da gestão pública de projetos e investimentos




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
<img src="../documentos/img/diagrama-bpmn-fluxo-as-is.png" alt="Diagrama de fluxo de negócio na arquitetura atual" width=100%>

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
  <img src="../documentos/img/Matriz de Risco.jpg" width="65%"><br>
  <sup>Fonte: Material produzido pelos autores (2025) </sup>
  </div>

### Riscos ligados ao sistema

&nbsp;&nbsp;&nbsp;&nbsp;Entre os riscos de maior criticidade estão a divergência de KPIs entre os relatórios gerados e o Power BI (R1) e as inconsistências de dados entre as fontes oficiais e o índice usado pela IA (R3), que afetam diretamente a confiabilidade da informação e a tomada de decisão. Para mitigá-los, a solução adota “fonte única de verdade” com contratos de KPI, testes de contrato antes da publicação e pipelines event-driven com reconciliação automática e alertas de divergência.

&nbsp;&nbsp;&nbsp;&nbsp;Como risco crítico de continuidade, backup/restore comprometidos (R8) pode violar RPO/RTO em incidentes. O plano prevê backups versionados e testados, runbook de DR e testes periódicos de restauração.

&nbsp;&nbsp;&nbsp;&nbsp;Em nível moderado, permissões por funcionário configuradas inadequadamente (R2) e taxonomia/metadados inconsistentes (R7) impactam governança, compliance e a eficácia do RAG. Serão tratados com RBAC/ABAC no Entra ID, testes end-to-end por persona, trilhas de auditoria, além de catálogo de dados e taxonomia oficial, campos obrigatórios e data owners claros.

&nbsp;&nbsp;&nbsp;&nbsp;Por fim, riscos de baixo P incluem exposição ou integridade indevida via IA (R4) e tempo de processamento em picos (R5). O primeiro é mitigado com filtro de permissão no retrieval, DLP, citação de fontes, validações automáticas e HITL; o segundo, com autoscaling, priorização por SLA e cache de consultas frequentes. Observabilidade insuficiente (R6) é tratada com SLOs, métricas, traces e correlação de logs, reduzindo o MTTR e prevenindo degradações silenciosas.

### Oportunidades de melhoria dos SLAs

&nbsp;&nbsp;&nbsp;&nbsp;A análise dos riscos atuais e das dores operacionais revela oportunidades claras para estabelecer Níveis de Serviço (SLAs) robustos para a nova arquitetura, focando no controle dos níveis de serviço que hoje são vulneráveis. As principais oportunidades são:

&nbsp;&nbsp;&nbsp;&nbsp;**1. SLA de Integridade e Precisão de Dados**
Esta é a oportunidade de maior criticidade, mitigando diretamente os riscos R1 e R3 ("Inconsistência de dados" e "Relatório com KPI diferente do oficial").

**Métrica (KPI):** Taxa de Divergência de Dados.

**Meta (SLA):** < 1% (Idealmente 0%) de divergência entre os dados nas Listas do SharePoint e os valores exibidos nos dashboards do Power BI e nas respostas da IA.

**Oportunidade / Mecanismo Técnico:**

**Fonte Única da Verdade (SSoT):** A nova arquitetura irá impor, por design, que o SharePoint seja a "fonte única da verdade" para todos os dados do portfólio.

**Testes de Contrato e Reconciliação:** Implementar "testes de contrato" que validem o schema dos dados antes de serem consumidos. Adicionalmente, "pipelines event-driven com reconciliação automática" irão verificar ativamente por divergências e disparar alertas, garantindo a meta de precisão do TAPI.


&nbsp;&nbsp;&nbsp;&nbsp;**2. SLA de Segurança e Confidencialidade**
Mitiga os riscos R2 ("Permissões... configuradas de forma errada") e R4 ("Exposição... indevida via IA"), atendendo à demanda de "confidencialidade" do TAPI.

**Métrica (KPI):** Tempo de Aplicação de Permissão (TAP) e Taxa de Conformidade de Acesso (TCA).

**Meta (SLA):** TAP < 4 horas (Permissões de acesso ou revogação aplicadas em todo o ecossistema) e TCA de 100% (Zero acessos indevidos detectados em auditorias).

**Oportunidade / Mecanismo Técnico:**

**Gestão Centralizada de Identidade:** Utilizar o "Microsoft Entra ID" como o único ponto de gestão de identidade.

**Governança Automatizada (RBAC/ABAC):** Implementar um modelo de Controle de Acesso Baseado em Papéis (RBAC) e Atributos (ABAC) que propague as permissões automaticamente para o SharePoint, Power BI e, crucialmente, para o "filtro de permissão no retrieval" da IA. Isso elimina o erro humano do gerenciamento dual.

&nbsp;&nbsp;&nbsp;&nbsp;**3. SLA de Rastreabilidade e Auditoria**
Atende diretamente à exigência do TAPI por "rastreabilidade adequada" e "suporte ao não repúdio".


**Métrica (KPI):** Cobertura de Log de Ações Críticas.

**Meta (SLA):** 100% de cobertura para todas as operações de escrita (Criação, Modificação, Exclusão) e leitura de dados sensíveis.

**Oportunidade / Mecanismo Técnico:**

**Trilhas de Auditoria Completas:** A arquitetura irá garantir que "trilhas de auditoria completas" sejam geradas para todas as ações relevantes.


**Centralização de Logs:** Esses logs não ficarão apenas nas ferramentas de origem; eles serão centralizados (ex: em um Log Analytics Workspace no Azure) para permitir auditorias de conformidade e investigações de segurança de forma rápida e eficiente, garantindo o "não repúdio".

&nbsp;&nbsp;&nbsp;&nbsp;**4. SLA de Desempenho e Eficiência**
Aborda o risco R5 ("Tempo de processamento... em picos") e o objetivo principal de "Eficiência" do TAPI.

**Métrica (KPI) - Desempenho:** Tempo de Resposta de Consultas (p95).

**Meta (SLA) - Desempenho:** 95% das consultas de relatórios e dashboards em < 3 segundos, mesmo em janelas de pico.

**Oportunidade (KPI) - Eficiência:** % de Tarefas Manuais Automatizadas.


**Meta (SLA) - Eficiência:** Automatizar > 80% das tarefas manuais de compilação e geração de "Relatórios Automatizados"  e termos.

**Oportunidade / Mecanismo Técnico:**

**Escalabilidade e Cache:** A arquitetura será projetada para "autoscaling, priorização por SLA e cache de consultas frequentes", garantindo o desempenho dos relatórios.


**Automação de Processos:** Usar os dados agora estruturados e confiáveis (SLA de Integridade) para alimentar fluxos de Power Automate que geram os "Relatórios Automatizados" , eliminando o trabalho manual e liberando a equipe do PMO para atividades estratégicas.
---

# 3. Visão de Modelo Comportamental (Simulação do Sistema Atual)

Esta seção deve apresentar a **modelagem comportamental** do sistema atual e os **experimentos de simulação** realizados para observar seu comportamento frente a cenários críticos, especialmente aqueles relacionados a **Requisitos Não Funcionais (RNFs)**, como desempenho, segurança, privacidade e tolerância a falhas.

---

## 3.1 Estrutura Estática do Modelo

A estrutura estática do modelo de simulação foi desenvolvida para avaliar o comportamento do sistema atual em relação aos três requisitos não funcionais prioritários identificados. O modelo considera os elementos críticos do sistema e suas interações, permitindo a análise de cenários de uso real e situações de estresse.

### A. Elementos do Sistema por RNF

#### 1. Segurança de Acesso
- **Componentes Principais:**
  - Azure Active Directory (AAD)
  - SharePoint Security Layer
  - Power BI Row-Level Security (RLS)
  - Sistema de Logs e Auditoria

- **Parâmetros de Simulação:**
  - Taxa de requisições de acesso (req/min)
  - Distribuição de tipos de usuário (admin/editor/viewer)
  - Tempo médio de autenticação
  - Taxa de tentativas de acesso não autorizado

#### 2. Integridade de Dados
- **Componentes Principais:**
  - SharePoint Lists e Libraries
  - Power Automate Flows
  - Power BI Datasets
  - Sistema de Validação de Dados

- **Parâmetros de Simulação:**
  - Volume de transações simultâneas
  - Taxa de sincronização entre sistemas
  - Tempo de processamento por validação
  - Taxa de detecção de inconsistências

#### 3. Transparência e Auditabilidade
- **Componentes Principais:**
  - Security & Compliance Center
  - Sistema de Logs Imutáveis
  - Gerador de Relatórios de Auditoria
  - Monitor de Atividades Suspeitas

- **Parâmetros de Simulação:**
  - Volume de eventos registrados/segundo
  - Tempo de geração de relatórios
  - Taxa de detecção de anomalias
  - Capacidade de armazenamento de logs

### B. Estrutura e Conexões

#### 1. Modelo de Simulação de Acessos Simultâneos

```mermaid
flowchart LR
    U[Usuários] --> Q[Queue]
    Q --> AAD[AAD Auth]
    AAD --> TP[Thread Pool]
    TP --> R[Recursos]
    Q --> M[Métricas]
    AAD --> SL[Security Logs]
    TP --> P[Performance]
```

**Parâmetros de Processamento:**
- Entrada: 100 requisições/minuto em pico
- Threads: 20 processamentos paralelos
- Capacidade da fila: 50 requisições pendentes
- Tempo médio de processamento: 2 segundos/requisição

#### 2. Modelo de Simulação de Integridade

```mermaid
flowchart LR
    D[Dados] --> V[Validation]
    V --> Q[Queue]
    Q --> P[Processing]
    P --> S[Storage]
    V --> VL[Validation Log]
    Q --> WT[Wait Time]
    P --> E[Errors]
    S --> C[Consistency Check]
```

**Parâmetros de Processamento:**
- Taxa de entrada: 50 operações/minuto
- Validações simultâneas: 10
- Tempo médio de validação: 1.5 segundos
- Capacidade do buffer: 100 itens

#### 3. Modelo de Auditoria

```mermaid
flowchart LR
    E[Events] --> C[Collector]
    C --> B[Buffer]
    B --> P[Processor]
    P --> S[Storage]
    C --> RT[Real-time Monitor]
    B --> BA[Batch Analysis]
    P --> A[Analysis Engine]
    S --> R[Reports]
```

**Parâmetros de Processamento:**
- Taxa de eventos: 200/segundo (média)
- Tamanho do lote: 1000 eventos
- Período de retenção: 90 dias
- Modelo de processamento: Near real-time

### Justificativa de Parametrização

A escolha dos parâmetros baseia-se em:
- Volume atual de usuários do PMO (≈500)
- Picos de acesso em períodos de fechamento (2x normal)
- Requisitos de tempo de resposta (<3s)
- Políticas de segurança do Metrô-SP
- Capacidade da infraestrutura Microsoft 365

Esta estrutura permite simular cenários críticos como:
1. Sobrecarga de acessos simultâneos
2. Tentativas de violação de segurança
3. Consistência em atualizações concorrentes
4. Capacidade de auditoria em tempo real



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

## 4.1 Requisitos Não Funcionais do Sistema Novo

&nbsp;&nbsp;&nbsp;&nbsp;No contexto do sistema de gestão de portfólio do PMO do Metrô-SP, a identificação e o tratamento adequado dos requisitos não funcionais são fundamentais para garantir a robustez, segurança e eficiência operacional da plataforma. Através de uma análise detalhada do sistema atual, foram identificados diversos pontos críticos que necessitam de atenção especial no desenvolvimento da nova arquitetura. A seguir, apresentamos uma lista abrangente das vulnerabilidades encontradas, seguida por um detalhamento aprofundado dos três requisitos não funcionais mais críticos para o sucesso do projeto.

&nbsp;&nbsp;&nbsp;&nbsp;A análise do sistema atual identificou os seguintes requisitos não funcionais com vulnerabilidades significativas:

### 1. Segurança de Acesso (Access Security)
- **Vulnerabilidade**: Gerenciamento manual e descentralizado de permissões entre SharePoint e Power BI
- **Impacto**: Risco de acessos indevidos ou negados devido à falta de sincronização automática
- **Problema**: Ausência de sistema automático de definição de permissões baseado em cargos e portfólios

### 2. Integridade de Dados (Data Integrity)
- **Vulnerabilidade**: Transcrição manual de dados entre sistemas (Miro para SharePoint)
- **Impacto**: Alto risco de erros de digitação e inconsistências
- **Problema**: Falta de validação automática das informações inseridas

### 3. Rastreabilidade (Traceability)
- **Vulnerabilidade**: Ausência de registro de alterações e histórico de modificações
- **Impacto**: Impossibilidade de identificar autores e momentos de mudanças
- **Problema**: Falta de auditoria nas alterações de documentos e dados

### 4. Padronização (Standardization)
- **Vulnerabilidade**: Ausência de formato padrão para cronogramas e relatórios
- **Impacto**: Múltiplos formatos de documentos (MS Project, Excel, PowerPoint, Word)
- **Problema**: Dificuldade na consolidação e comparação de dados entre projetos

### 5. Interoperabilidade (Interoperability)
- **Vulnerabilidade**: Integração limitada entre as ferramentas do ecossistema
- **Impacto**: Desconexão entre Miro e bases de dados estruturadas
- **Problema**: Falta de automação na sincronização de dados entre sistemas

### 6. Mensurabilidade (Measurability)
- **Vulnerabilidade**: Ausência de métricas padronizadas para benefícios dos projetos
- **Impacto**: Falta de metodologia clara para medição de resultados
- **Problema**: Dificuldade na avaliação objetiva do sucesso dos projetos

### 7. Disponibilidade de Dados (Data Availability)
- **Vulnerabilidade**: Dependência de atualizações manuais mensais
- **Impacto**: Risco de dados desatualizados ou inconsistentes
- **Problema**: Falta de atualização em tempo real das informações críticas

### 8. Recuperabilidade (Recoverability)
- **Vulnerabilidade**: Ausência de sistema de backup automático
- **Impacto**: Risco de perda de dados em caso de exclusões acidentais
- **Problema**: Falta de mecanismos de recuperação de versões anteriores

&nbsp;&nbsp;&nbsp;&nbsp;Estas vulnerabilidades identificadas servem como base para o desenvolvimento dos requisitos não funcionais do novo sistema, que deverão endereçar cada um destes pontos críticos com soluções específicas e mensuráveis. A partir desta análise abrangente, foram selecionados três requisitos não funcionais prioritários para um detalhamento mais aprofundado, considerando seu impacto direto na operação do PMO e na segurança das informações do Metrô-SP. Estes requisitos - Segurança de Acesso, Integridade de Dados e Transparência e Auditabilidade - formam os pilares fundamentais da nova arquitetura e serão descritos em detalhes a seguir.

### 1. Segurança de Acesso

&nbsp;&nbsp;&nbsp;&nbsp;O sistema proposto deverá garantir a máxima proteção dos dados e informações do portfólio de projetos do Metrô de São Paulo. Toda operação realizada, seja consulta, inserção ou atualização de dados, estará restrita a ambientes homologados, utilizando exclusivamente plataformas do ecossistema Microsoft 365, já aprovadas pelo setor de tecnologia e compliance da empresa. O controle de acesso será feito por meio da autenticação centralizada do Azure Active Directory, permitindo a identificação e segmentação de usuários segundo grupos e papéis predefinidos, como administradores, editores, visualizadores e auditores.

&nbsp;&nbsp;&nbsp;&nbsp;Nenhum dado sensível do portfólio — como indicadores de avanço de projeto, custos, marcos, relatórios e documentos internos — poderá ser transferido, exportado ou sincronizado com sistemas externos não autorizados. O tráfego de informações entre os componentes do sistema (SharePoint, Power Automate, Power BI, Teams) ocorrerá via conectores oficiais e criptografados, garantindo integridade na transmissão. As informações armazenadas, por sua vez, serão criptografadas em repouso, com gestão de chaves feita diretamente pela infraestrutura Microsoft, reforçando os mecanismos de proteção contra acessos indevidos. Todos os acessos e operações relevantes serão registrados em logs imutáveis, permitindo revisão e auditoria a qualquer momento. O cumprimento das exigências da LGPD e das políticas de privacidade internas será monitorado continuamente, incluindo auditorias periódicas para verificar a conformidade do uso do sistema.

### 2. Integridade de Dados

&nbsp;&nbsp;&nbsp;&nbsp;O sistema deverá assegurar que todos os dados relacionados à gestão do portfólio de projetos do Metrô permaneçam corretos, completos e consistentes ao longo do tempo. Para isso, cada nova inserção ou atualização — desde o cadastro de um novo projeto até a atualização de indicadores de desempenho ou anexação de documentos — será submetida a rotinas automáticas de validação, que buscam inconsistências, omissões ou informações fora do padrão estabelecido pela área de processos do PMO.

&nbsp;&nbsp;&nbsp;&nbsp;O fluxo de informações entre SharePoint, Power Automate e Power BI será sincronizado automaticamente, evitando que atualizações feitas em um sistema não se reflitam adequadamente nos demais. Qualquer alteração relevante, seja em dados de projeto, status, indicadores ou documentos, terá sua versão registrada, incluindo autor da modificação, data/hora e histórico das mudanças. Para evitar conflitos, em operações simultâneas, o sistema alertará os usuários sobre tentativas concorrentes de edição, prevenindo sobrescritas ou perda de dados.

&nbsp;&nbsp;&nbsp;&nbsp;Adicionalmente, a interface do sistema deverá ser desenhada para facilitar o preenchimento correto, oferecendo sugestões automáticas e bloqueando ações que possam acarretar erros humanos, como dados obrigatórios ausentes, formatos inválidos ou duplicação de registros. Isso contribui para um fluxo de trabalho seguro e confiável para o PMO.


### 3. Transparência e Auditabilidade

&nbsp;&nbsp;&nbsp;&nbsp;A solução a ser desenvolvida precisa garantir total transparência na condução dos processos e facilitar a auditabilidade das operações realizadas. Cada movimentação relevante — consulta, inserção, atualização, exclusão, exportação de dados, geração de relatórios ou visualização de indicadores — deverá ser registrada detalhadamente em logs imutáveis, contendo identificação do usuário, timestamp, operação realizada e contexto do evento.

&nbsp;&nbsp;&nbsp;&nbsp;O sistema permitirá a geração automatizada de relatórios de auditoria que documentam o uso, as ações dos usuários e eventuais tentativas de acesso indevido. Perfis específicos de auditoria poderão acessar esses registros para análise detalhada, mas sem permissão de alterar os dados originais. O sistema emitirá alertas automáticos para gestores e administradores no caso de ações suspeitas — como acessos fora do padrão, alterações em informações sensíveis, exportações massivas ou tentativas repetidas de acesso sem autorização.

&nbsp;&nbsp;&nbsp;&nbsp;Ferramentas nativas de monitoramento da Microsoft, como o Security & Compliance Center, serão integradas ao sistema para proporcionar análise contínua dos logs, facilitando ações rápidas em resposta a incidentes e fortalecendo a governança sobre as informações do portfólio. Dessa forma, o sistema oferecerá robustez no controle e rastreabilidade, indispensáveis para o cenário crítico de gestão de grandes projetos metroviários.

&nbsp;&nbsp;&nbsp;&nbsp;Estes três requisitos não funcionais detalhados acima são críticos da nova arquitetura proposta, estabelecendo as bases para um sistema mais seguro, confiável e auditável. As soluções técnicas apresentadas, fundamentadas nas capacidades do ecossistema Microsoft 365, garantirão não apenas a resolução das vulnerabilidades identificadas, mas também proporcionarão uma plataforma escalável e preparada para as demandas futuras do PMO do Metrô-SP.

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

O sistema atual de gestão de portfólio do PMO do Metrô-SP é formado por várias ferramentas do ecossistema Microsoft 365 (SharePoint, Power BI, Excel, Project, Word, PowerPoint, Forms e Power Automate).  
Apesar disso, a integração entre elas é limitada, e boa parte do processo ainda depende de envios de arquivos locais, digitação manual e controle por formulários.  

A seguir, estão os principais requisitos não funcionais avaliados, com exemplos práticos do dia a dia do PMO, e a forma como cada um se comporta hoje em termos de **entrada**, **saída** e **controle**.

## 1. Acesso e Controle de Permissões  
### A. Entrada  

Durante o ciclo de operação, um usuário solicitou acesso via Teams e recebeu liberação manual da equipe de Tecnologia.  
Como o controle não é automatizado por função ou portfólio, esse usuário obteve acesso a 10 arquivos que não faziam parte de seu projeto.  
Esses acessos ocorreram sem restrições de papel (“role”) ou atributo (“attribute”), permitindo inclusive a edição de documentos de outros portfólios.  

### B. Saída  
Foram 10 arquivos visualizados e editados sem permissão, sem que houvesse logs centralizados indicando quem realizou a alteração, quando ocorreu ou qual foi o conteúdo modificado.  
A falta de rastreabilidade impossibilitou a identificação do responsável e exigiu a recuperação manual de versões antigas no SharePoint.

### C. Controle do RNF  
O controle é manual e reativo: se um arquivo for excluído ou alterado indevidamente, não há trilha clara de quem realizou a ação.  
O Power Automate apenas envia notificações de aprovação, mas não garante rastreabilidade.  
Isso já gerou casos práticos em que um cronograma foi sobrescrito por engano e precisou ser reconstruído a partir de versões antigas salvas localmente.  


## 2. Integridade e Qualidade dos Dados  

### A. Entrada  
Durante o ciclo mensal, cada líder de projeto enviou planilhas Excel por e-mail contendo informações de status, cronogramas e indicadores.  
O PMO precisou copiar manualmente cerca de 25 planilhas diferentes para o SharePoint, transferindo dados célula por célula.  
Durante o processo, foram identificadas inconsistências entre os valores informados, como divergências em prazos e percentuais de avanço, exigindo contato individual com os gestores para confirmação.  

### B. Saída  
Após o carregamento manual, o Power BI apresentou discrepâncias em 8 projetos: os indicadores exibidos nos dashboards não coincidiam com os dados mais recentes das planilhas originais**.  
Os relatórios consolidados enviados à Diretoria continham valores desatualizados e inconsistentes, gerando retrabalho e necessidade de correção manual posterior.  
 

### C. Controle do RNF  
Não há validação automática: campos obrigatórios podem ficar em branco, relatórios podem ser enviados em diferentes formatos e indicadores podem ser inconsistentes, devido à falta de confiabilidade dos dados.  
O PMO usa filtros no Excel e revisões manuais para detectar erros, o que consome muito tempo e gera retrabalho.  

## 3. Transparência e Auditabilidade  

### A. Entrada  
Durante a atualização mensal, os líderes de projeto enviaram 15 arquivos Word e Excel com status e indicadores, anexados diretamente ao SharePoint.  
Essas atualizações foram realizadas sem geração automática de logs ou trilha de auditoria, impossibilitando o registro de quem realizou cada modificação e em qual data.  

### B. Saída  
Foram identificadas alterações em 5 registros críticos sem que houvesse informações sobre quem editou, quando a edição ocorreu ou qual campo foi alterado.  
O histórico de versões do SharePoint apresentou apenas a data da última modificação, sem detalhamento do conteúdo alterado, dificultando a validação dos dados durante revisões semestrais de portfólio.  


### C. Controle do RNF  
Não existe auditoria centralizada.  
Isso causa confusão e aumenta o risco de apresentar informações divergentes à diretoria, especialmente durante as revisões semestrais de portfólio, quando decisões estratégicas dependem de dados consolidados e precisos.  
Em casos de inconsistência por alterações indevidas, não é possível construir uma trilha de auditoria clara e rápida para encontrar informações sobre a origem da divergência.

<div align="center">
  <sub>Figura 5.2.1 - Diagrama ATAM</sub><br>
  <img src="../documentos/img/M08S03_diagrama.png" width="65%"><br>
  <sup>Fonte: Material produzido pelos autores (2025) </sup>
  </div>


## Conclusão da Análise ATAM (Situação Atual)

A análise mostra que o sistema atual do PMO do Metrô-SP opera de forma fragmentada e manual, com forte dependência de retrabalho humano e pouco suporte automatizado aos processos de governança de portfólio.

### Principais problemas observados

## Conclusão da Análise ATAM (Situação Atual)

A análise mostra que o sistema atual do PMO do Metrô-SP opera de forma fragmentada e manual, com forte dependência de retrabalho humano e pouco suporte automatizado aos processos de governança de portfólio.

### Principais problemas observados

- Acesso sem controle real: permissões são concedidas manualmente, sem logs ou auditoria.  
- Inconsistência de dados: cada gestor envia informações em formatos diferentes, causando divergências nos dashboards e relatórios.  
- Falta de rastreabilidade: alterações não possuem histórico confiável; não é possível identificar com clareza quem alterou o quê.  
- Ausência de padronização: TAPs, cronogramas e relatórios seguem modelos distintos em cada área, dificultando a consolidação.  
- Baixa eficiência operacional: boa parte do tempo do PMO é gasto revisando, consolidando e corrigindo dados, em vez de atuar em análise e governança.

Essas vulnerabilidades comprometem diretamente a confiabilidade das informações apresentadas à Diretoria e limitam a capacidade do PMO de atuar de forma mais estratégica e preditiva.

A próxima etapa da análise ATAM apresentará como a nova arquitetura pretende corrigir essas lacunas, incorporando automação, governança e rastreabilidade integradas no ecossistema Mic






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



# 8.1 Especificação e Codificação dos Testes Não Funcionais dos Componentes (TDD)

Esta etapa tem como foco garantir que os mecanismos arquiteturais implementados atendam aos Requisitos Não Funcionais (RNFs) definidos no diagnóstico ATAM, especialmente os relacionados a Acesso e Permissões (R2), Integridade dos Dados, Transparência/Auditabilidade e Desempenho Operacional.
A abordagem adotada foi o Desenvolvimento Orientado a Testes (TDD), o que permite validar cada componente e automatização logo na fase inicial de implementação, reduzindo retrabalho e garantindo a aderência às táticas arquiteturais propostas.

---

## A. Definição de Cenários de Teste

Os testes foram elaborados para simular situações reais do dia a dia do PMO, com foco em segurança, integridade e rastreabilidade, utilizando os principais componentes do ecossistema Microsoft 365: SharePoint, Power Automate, Purview Compliance Center e scripts Python de auditoria e sincronização de dados.

---

### Cenário 1 – Controle de Acesso e Permissões (RNF: Segurança)

**Objetivo:**
Garantir que os acessos a listas e relatórios estejam restritos conforme o papel do usuário (PMO, Gestor de Projeto ou Diretoria).

**Procedimento de Teste:**

1. Acesse o SharePoint autenticado como usuário PMO.
2. Tente alterar sua permissão de PMO para Diretor diretamente na configuração da lista (simulando erro de permissão).
3. Em seguida, tente abrir um relatório da Diretoria, fora do escopo do seu papel.
4. Observe o comportamento do sistema e registre o evento no Purview Compliance Center.

**Resultado Esperado:**

* O SharePoint deve negar automaticamente a tentativa de alteração de papel.
* O acesso ao relatório deve ser bloqueado.
* Um log de auditoria deve ser gerado contendo: nome do usuário, ação tentada, data/hora e resultado (bloqueado).
* O Power Automate deve enviar uma notificação de alerta à equipe de governança.

**Critério de Aceitação:**
100% das tentativas indevidas de acesso ou alteração devem ser bloqueadas e registradas no log.

---

### Cenário 2 – Integridade e Qualidade dos Dados (RNF: Confiabilidade)

**Objetivo:**
Verificar se os dados de status dos projetos enviados pelos gestores são inseridos corretamente no SharePoint, sem perda, duplicação ou inconsistência.

**Procedimento de Teste:**

1. Cada gestor de projeto envia sua planilha Excel com o status do mês via Teams.
2. O script Python é executado para ler a planilha, validar campos obrigatórios e inserir os dados automaticamente nas listas do SharePoint.
3. Após a importação, execute o Power BI conectado ao SharePoint e compare os indicadores exibidos com os da planilha original.
4. Simule um erro: altere manualmente um valor diretamente na lista SharePoint (ex: “progresso físico: 80% → 40%”).

**Resultado Esperado:**

* O script deve rejeitar dados incompletos (ex: campos vazios, formatos incorretos).
* Nenhum registro duplicado deve ser criado.
* Divergências devem ser detectadas automaticamente e marcadas com status “inconsistente”.
* Logs de inconsistências devem ser registrados no Purview para auditoria.

**Critério de Aceitação:**
Todos os campos obrigatórios devem ser preenchidos corretamente e não deve haver divergência entre os dados originais e os carregados.

---

### Cenário 3 – Transparência e Auditabilidade (RNF: Rastreabilidade)

**Objetivo:**
Verificar se todas as modificações em registros do portfólio (SharePoint Lists) são rastreadas automaticamente e acessíveis para auditoria.

**Procedimento de Teste:**

1. Um gestor de projeto atualiza o campo “Risco do Projeto” de Baixo para Crítico.
2. O Power Automate é acionado automaticamente pela condição “quando um item for modificado”.
3. O fluxo registra o log da alteração no Microsoft Purview e insere uma cópia da modificação em uma lista auxiliar de auditoria.
4. Posteriormente, acesse o painel de logs do Purview e verifique se a modificação aparece com os metadados corretos.

**Resultado Esperado:**

* Cada modificação deve gerar um log automático contendo: usuário, data/hora, campo alterado e valor anterior/atual.
* O Power Automate deve notificar o responsável pelo projeto sobre a atualização.
* O log deve ser visível no painel do Purview dentro de 1 minuto após a alteração.

**Critério de Aceitação:**
100% das alterações realizadas devem estar registradas e rastreáveis em até 60 segundos.

---

### Cenário 4 – Desempenho e Eficiência Operacional (RNF: Performance)

**Objetivo:**
Avaliar o tempo de execução das automações e o desempenho do sistema durante ciclos mensais de atualização, simulando picos de carga.

**Procedimento de Teste:**

1. Popule a lista SharePoint com 1.000 registros de projetos ativos.
2. Execute o fluxo do Power Automate responsável pela atualização mensal.
3. Monitore o tempo total de execução e o consumo de recursos (CPU/memória) no painel de desempenho.
4. Repita o teste com o script Python de sincronização, medindo o tempo médio de atualização por 100 registros.

**Resultado Esperado:**

* Tempo médio ≤ 15 segundos por lote de 100 registros.
* Nenhum timeout ou erro de execução.
* Utilização de CPU ≤ 70% durante o processo.

**Critério de Aceitação:**
O sistema deve se manter estável, com 95% das execuções concluídas dentro dos limites definidos.

---

## B. Estratégia de Implementação dos Testes (TDD)

A implementação dos testes seguiu o ciclo Red → Green → Refactor do TDD, garantindo validação contínua dos componentes:

1. **Criação dos Casos de Teste:**

   * Escrita de testes unitários em Python (pytest) para scripts de automação.
   * Criação de fluxos de teste no Power Automate para monitoramento de eventos em tempo real.

2. **Implementação dos Mecanismos:**

   * Desenvolvimento mínimo para passar em cada teste (bloqueio de acesso, geração de logs, sincronização de dados).

3. **Execução Automatizada dos Testes:**

   * Testes de carga e performance realizados em ambiente de homologação (SharePoint de teste).
   * Coleta automática de logs e resultados via Purview API e relatórios de Power BI.

4. **Refinamento e Reexecução:**

   * Correção de falhas detectadas até atingir os critérios de aceitação.
   * Nova execução automatizada até 100% de conformidade.

---

## C. Alinhamento com as Simulações do Projeto

Os cenários de teste foram definidos com base nas simulações de Cadeia de Markov e no diagnóstico ATAM:

* As probabilidades de falha e degradação obtidas na simulação foram utilizadas como parâmetros de tolerância nos testes de desempenho.
* As vulnerabilidades do ATAM (como falhas de permissão e inconsistência de dados) orientaram os casos de teste de segurança e integridade.

---

## D. Critérios Gerais de Aceitação

| Tipo de Teste         | Resultado Esperado                           | Aceitação           |
| --------------------- | -------------------------------------------- | ------------------- |
| Controle de Acesso    | Bloqueio automático e log registrado         | 100%                |
| Integridade dos Dados | Dados idênticos entre fonte e destino        | 100%                |
| Auditabilidade        | Log completo e visível no Purview em até 60s | 100%                |
| Desempenho            | Execução ≤ 15s / 100 registros               | ≥ 95% das execuções |


Em resumo, os testes não funcionais validados via TDD asseguram que o novo ambiente do PMO do Metrô-SP opere de forma segura, íntegra, rastreável e eficiente, reduzindo drasticamente o risco de permissões incorretas, inconsistência de dados e falhas operacionais.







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

