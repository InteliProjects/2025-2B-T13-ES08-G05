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


# Sumário

- [1. Orçamento Completo do Projeto](#1-orçamento-completo-do-projeto)
- [2. Custos Diretos do Projeto](#2-custos-diretos-do-projeto)
  - [2.1 Mão de Obra](#21-mão-de-obra)
  - [2.2 Licenças, Nuvem e Insumos Diretamente Ligados à Entrega](#22-licenças-nuvem-e-insumos-diretamente-ligados-à-entrega)
- [3. Despesas Operacionais Associadas](#3-despesas-operacionais-associadas)
- [4. Base de Cálculo (custos + despesas)](#4-base-de-cálculo-custos--despesas)
- [5. Carga Tributária (impostos)](#5-carga-tributária-impostos)
- [6. Margem de Lucro Desejada](#6-margem-de-lucro-desejada)
- [7. Cálculo do Preço Final do Projeto](#7-cálculo-do-preço-final-do-projeto)
  - [7.1 Receita Líquida Alvo](#71-receita-líquida-alvo)
  - [7.2 Preço Final com Impostos "por dentro"](#72-preço-final-com-imposto-por-dentro)
  - [7.3 Demonstração Simplificada (DRE)](#73-demonstração-simplificada-dre)
  - [7.4 Condições Comerciais SUgeridas](#74-condições-comerciais-sugeridas)
- [8. Observações de Realismo e Viabilidade](#8-observações-de-realismo-e-viabilidade)

# 1. Orçamento Completo do Projeto

&emsp;Esta seção apresenta o orçamento completo do projeto de PMO Digital para o Metrô-SP, considerando a solução de governança de portfólio construída sobre o ecossistema Microsoft 365/Azure.

O objetivo é estimar quanto seria cobrado de um cliente real para:

- estruturar o modelo de dados e repositórios no SharePoint Online;
- implementar fluxos de automação e governança com Power Automate;
- construir dashboards e indicadores de portfólio em Power BI;
- configurar controles de acesso, trilhas de auditoria e políticas de compliance com Entra ID/Azure AD, Purview, Log Analytics e Microsoft Sentinel;
- conduzir workshops, testes, ajustes e adoção junto ao PMO.

O orçamento está organizado em:

- Custos diretos (equipe, licenças/consumo de nuvem e insumos de entrega);
- Despesas operacionais associadas (comunicação, suporte, ferramentas administrativas, logística);
- Carga tributária estimada;
- Margem de lucro com base em estratégia de mercado;
- Preço final do projeto, com visão de DRE simplificada.

Todos os valores estão em R$ (BRL) e são suportados por uma planilha de cálculo em Excel.

# 2. Custos Diretos do Projeto

## 2.1 Mão de Obra

&emsp;As horas abaixo representam o esforço total estimado ao longo do projeto, e não uma alocação fixa mensal.  
Consideramos um projeto com duração aproximada de 2 a 3 meses, em que cada função alterna semanas de maior e menor dedicação. Ao final, o esforço acumulado por pessoa fica em torno de 80 horas.

Também ampliamos as funções críticas (desenvolvimento M365, engenharia de dados e segurança) para refletir a complexidade do contexto Metrô-SP.

| Função                                   | Qtde de Pessoas | Horas por Pessoa (esforço total) | Total de Horas | Valor Hora (R$) | Custo Total (R$) |
|------------------------------------------|-----------------|-----------------------------------|----------------|-----------------|------------------|
| Product Owner / Analista de Negócios     | 1               | 80                                | 80             | 120,00          | 9.600,00         |
| Arquiteto de Solução / Tech Lead         | 1               | 80                                | 80             | 150,00          | 12.000,00        |
| Desenvolvedor M365 / Automação 1         | 2               | 80                                | 160            | 120,00          | 19.200,00        |
| Desenvolvedor M365 / Automação 2         | 2               | 80                                | 160            | 120,00          | 19.200,00        |
| Engenheiro de Dados / BI                 | 2               | 80                                | 160            | 130,00          | 20.800,00        |
| Especialista em Segurança & Compliance   | 2               | 80                                | 160            | 140,00          | 22.400,00        |
| UX / Change Management                   | 1               | 80                                | 80             | 110,00          | 8.800,00         |
| **Total**                                | **11**          | –                                 | **880**        | –               | **112.000,00**   |

**Premissa de mercado (valores/hora)**  
&emsp;Os valores entre R$ 110,00/h e R$ 150,00/h representam o preço hora de consultoria de uma empresa de tecnologia atendendo um cliente corporativo, já incorporando salários, encargos, custos indiretos e uma margem mínima.  
O objetivo é construir um cenário realista e coerente, e não reproduzir o salário individual de cada profissional.

## 2.2 Licenças, Nuvem e Insumos Diretamente Ligados à Entrega

Assumimos que o Metrô já possui licenças corporativas do Microsoft 365, e consideramos apenas o consumo incremental e insumos específicos para o projeto:

| Item                                                                 | Valor (R$)  |
|----------------------------------------------------------------------|------------:|
| Custo de equipe (soma das funções da Tabela 5.1.1)                   | 112.000,00  |
| Consumo Azure / Log Analytics / Sentinel (≈ 6 meses)                 | 6.000,00    |
| Power Automate Premium (3 fluxos críticos, 6 meses)                  | 2.400,00    |
| Consultoria externa pontual em segurança (8h)                        | 2.000,00    |
| Materiais e conteúdo para treinamento (apostilas, vídeos, guias)     | 1.000,00    |
| **Total de custos diretos**                                          | **123.400,00** |

# 3. Despesas Operacionais Associadas

Despesas necessárias para viabilizar o projeto como negócio, mas que não se traduzem diretamente em entregáveis técnicos:

| Despesa                                                                                 | Valor (R$) |
|-----------------------------------------------------------------------------------------|-----------:|
| Comunicação interna e materiais de adoção (campanhas, peças, apresentações)            | 3.000,00   |
| Suporte e atendimento em regime de hypercare (≈ 2 meses pós-implantação)             | 4.000,00   |
| Ferramentas administrativas e de gestão (Jira/DevOps, Miro, domínio, gestão de times)  | 2.500,00   |
| Deslocamentos, reuniões presenciais e logística                                         | 3.000,00   |
| **Total de despesas operacionais**                                                     | **12.500,00** |

# 4. Base de Cálculo (custos + despesas)

Somando custos diretos e despesas operacionais, temos a base econômica do projeto:

- Custos diretos: R$ 123.400,00  
- Despesas operacionais: R$ 12.500,00  

**Base (custos + despesas) = R$ 135.900,00**

Essa base é usada para calcular a tributação e a margem de lucro.

# 5. Carga Tributária (impostos)

&emsp;Para efeitos de planejamento, consideramos uma alíquota efetiva de 15% sobre a receita bruta (faturamento), consolidando tributos como ISS, PIS/COFINS, IRPJ e CSLL em um único percentual.

&emsp;Seguindo a boa prática apontada na avaliação do projeto anterior, aplicamos o imposto “por dentro”, isto é, sobre o preço final (receita bruta), e não apenas sobre a base de custos.

- **t** = 15% = 0,15 (tributação sobre faturamento bruto)

# 6. Margem de Lucro Desejada

Definimos uma margem operacional alvo de 25% sobre a receita líquida:

- **m** = 25% = 0,25 (EBIT / Receita líquida)

**Justificativa da margem de 25%**

- Projeto com alta especialização técnica (M365, governança, segurança, dados).
- Contexto de órgão público/empresa de grande porte, com requisitos formais, riscos de escopo e necessidade de ajustes durante a implantação.
- Valor estratégico: melhora de governança de portfólio, transparência, integridade dos dados e segurança de acesso.

# 7. Cálculo do Preço Final do Projeto

## 7.1 Receita Líquida Alvo

Para garantir que, após pagar todos os custos/despesas, a empresa tenha 25% de margem operacional sobre a receita líquida, usamos:

- **Base** = R$ 135.900,00  
- **m** = 25%  

\[
\text{Receita líquida alvo (RL)} = \frac{\text{Base}}{1 - m}
\]

\[
RL = \frac{135.900,00}{1 - 0,25} = \frac{135.900,00}{0,75} = 181.200,00
\]

Logo, a empresa precisa de R$ 181.200,00 de receita líquida para atingir a margem de 25%.

## 7.2 Preço Final com Imposto "por dentro"

Sabendo que os tributos equivalem a 15% da receita bruta (P):

- **t** = 15% = 0,15  
- **RL** = P × (1 − t)

\[
P = \frac{RL}{1 - t}
\]

\[
P = \frac{181.200,00}{1 - 0,15} = \frac{181.200,00}{0,85} \approx 213.176,47
\]

Portanto, o preço final (receita bruta) do projeto é de aproximadamente R$ 213.176,47.

## 7.3 Demonstração Simplificada (DRE)

| Componente                                      | Valor (R$)      |
|------------------------------------------------|----------------:|
| **Preço final do projeto (Receita bruta)**     | 213.176,47      |
| (–) Impostos sobre receita (15% por dentro)    | 31.976,47       |
| **Receita líquida**                            | **181.200,00**  |
| (–) Base (custos diretos + despesas)           | 135.900,00      |
| **Resultado operacional (EBIT)**               | **45.300,00**   |
| **Margem operacional (EBIT / Receita líquida)**| **25,00%**      |

> Preço final sugerido: R$ 213.176,47

## 7.4 Condições Comerciais Sugeridas

Para fins de proposta, recomenda-se um faturamento por marcos, alinhado às fases do projeto:

- **20%** na aprovação e kick-off do projeto;  
- **20%** após conclusão da configuração inicial (SharePoint, fluxos principais);  
- **25%** após entrega dos dashboards e trilhas de auditoria configuradas;  
- **25%** após homologação do PMO e entrada em operação assistida (*hypercare*);  
- **10%** após o período de *hypercare* e fechamento do projeto.

Essa estrutura reduz risco para ambas as partes e é compatível com práticas de projetos de inovação e transformação digital.

# 8. Observações de Realismo e Viabilidade

- Os valores são compatíveis com um projeto corporativo de governança de portfólio em M365 para um cliente de grande porte.
- O uso de valores/hora de consultoria (e não salários) reflete a realidade de prestação de serviço B2B.
- A modelagem do imposto por dentro e da margem sobre a receita líquida facilita a rastreabilidade contábil e a leitura em DRE.
- A planilha em Excel com os cálculos detalhados (mão de obra, custos diretos, despesas, impostos, resumo) acompanha esta seção como evidência de transparência e rastreabilidade.

# 9. Planilha Excel

<div align="center">
  <sub>Figura 1 - Planilha Excel</sub><br>
  <img src="img/planilha-1.jpg" width="65%"><br>
  <sup>Fonte: Material produzido pelos autores (2025) </sup>
</div>

<div align="center">
  <sub>Figura 2 - Planilha Excel</sub><br>
  <img src="img/planilha-2.jpg" width="45%"><br>
  <sup>Fonte: Material produzido pelos autores (2025) </sup>
</div>

<div align="center">
  <sub>Figura 3 - Planilha Excel</sub><br>
  <img src="img/planilha-3.jpg" width="45%"><br>
  <sup>Fonte: Material produzido pelos autores (2025) </sup>
</div>

<div align="center">
  <sub>Figura 4 - Planilha Excel</sub><br>
  <img src="img/planilha-4.jpg" width="35%"><br>
  <sup>Fonte: Material produzido pelos autores (2025) </sup>
</div>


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