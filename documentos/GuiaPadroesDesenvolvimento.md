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



# Guia de Padrões de Desenvolvimento

## 📑 Sumário
- [1. Introdução](#1-introdução)
  - [1.1 Objetivo do Documento](#11-objetivo-do-documento)
- [2. Padrões de Codificação](#2-padrões-de-codificação)
  - [2.1 Naming Conventions](#21-naming-conventions)
  - [2.2 Formatação de Código](#22-formatação-de-código)
  - [2.3 Comentários e Documentação](#23-comentários-e-documentação)
- [3. Padrões de Projeto](#3-padrões-de-projeto)
  - [3.1 Design Patterns](#31-design-patterns)
  - [3.2 Arquitetura de Software](#32-arquitetura-de-software)
- [4. Práticas de Desenvolvimento](#4-práticas-de-desenvolvimento)
  - [4.1 Testes Automatizados](#41-testes-automatizados)
  - [4.2 Controle de Qualidade](#42-controle-de-qualidade)
- [5. Ferramentas e Tecnologias](#5-ferramentas-e-tecnologias)
  - [5.1 Ferramentas de Desenvolvimento](#51-ferramentas-de-desenvolvimento)
  - [5.2 Tecnologias e Frameworks](#52-tecnologias-e-frameworks)

---

# 1. Introdução

Durante esta fase inicial do projeto, o grupo está concentrado na **definição da arquitetura do sistema**, **documentação dos requisitos não funcionais** e **estabelecimento de boas práticas de desenvolvimento**.  
As tecnologias e frameworks específicos ainda **não foram definidos**, pois o foco principal está em criar uma **base sólida e sustentável** para o desenvolvimento posterior.

## 1.1 Objetivo do Documento

Este documento tem como objetivo **estabelecer padrões de codificação e práticas de desenvolvimento** que orientem a equipe a manter **qualidade, consistência e clareza** no código.  
Seguir padrões de desenvolvimento facilita a manutenção, melhora a legibilidade e promove a colaboração entre os membros da equipe, reduzindo falhas e retrabalho.

---

# 2. Padrões de Codificação

Os padrões de codificação têm como objetivo manter o código limpo, legível e consistente entre todos os desenvolvedores.

## 2.1 Naming Conventions

- **Variáveis e Funções:** Utilize `camelCase`.
  - Exemplos:
    ```javascript
    let userName = "John";
    function calculateTotal() { ... }
    ```

- **Classes e Interfaces:** Utilize `PascalCase`.
  - Exemplos:
    ```javascript
    class UserProfile { ... }
    interface PaymentGateway { ... }
    ```

- **Constantes:** Utilize `UPPER_CASE` com underscores.
  - Exemplo:
    ```javascript
    const MAX_USERS = 100;
    ```

## 2.2 Formatação de Código

- **Indentação:** Utilize **2 espaços** para cada nível.  
- **Linhas:** Mantenha o comprimento máximo em **80 caracteres**.  
- **Chaves:** Coloque a chave de abertura na **mesma linha** da declaração.  
  - Exemplo:
    ```javascript
    if (condition) {
      // código
    }
    ```

## 2.3 Comentários e Documentação

- **Comentários de Linha:** Use para explicar lógicas mais complexas.  
  Exemplo:  
  ```javascript
  // Calcula o total com desconto

/**
 * Calcula o total de um pedido.
 * @param {number} price - Preço do item.
 * @param {number} quantity - Quantidade do item.
 * @returns {number} Total calculado.
 */
function calculateTotal(price, quantity) {
  return price * quantity;
}


# 3. Padrões de Projeto

## 3.1 Design Patterns

Nesta fase, **a equipe ainda não definiu design patterns específicos**.  
O uso de padrões de projeto será avaliado posteriormente, à medida que o escopo técnico e os componentes principais do sistema forem definidos.  
Esses padrões servirão para resolver problemas recorrentes de forma eficiente e sustentável.

> **Sugestão de leitura:** [https://refactoring.guru/](https://refactoring.guru/)

---

## 3.2 Arquitetura de Software

Durante esta fase, o foco está na **definição da arquitetura e dos requisitos não funcionais**, como:

- Segurança da informação  
- Escalabilidade  
- Disponibilidade  
- Desempenho  
- Rastreabilidade e integridade dos dados  

A arquitetura seguirá o modelo de **três camadas**, que separa as responsabilidades em:

- **Camada de Apresentação:** interface e interação com o usuário.  
- **Camada de Negócios:** regras e lógica da aplicação.  
- **Camada de Dados:** acesso, persistência e controle das informações.  

> Essa estrutura garante flexibilidade e facilidade de manutenção, além de permitir a futura integração de tecnologias de automação e inteligência artificial.

---

# 4. Práticas de Desenvolvimento

## 4.1 Testes Automatizados

Os testes automatizados ainda não foram implementados, pois o grupo está priorizando a **estruturação da arquitetura e da base técnica**.  
Mesmo assim, algumas boas práticas já estão previstas para o futuro desenvolvimento:

- **Testes Unitários:** validar funções e módulos de forma isolada (ex.: Jest).  
- **Testes de Integração:** verificar a comunicação entre módulos (ex.: Cypress).  
- **Testes End-to-End (E2E):** validar o fluxo completo do sistema, simulando o uso real.  

Essas práticas serão implementadas quando a **stack tecnológica** estiver definida e o ambiente de desenvolvimento estiver consolidado.

---

## 4.2 Controle de Qualidade

- **Revisão de Código:** todo commit deverá ser revisado por outro desenvolvedor antes de ser aceito na branch principal.  
- **Análise Estática:** ferramentas como **ESLint** e **Prettier** serão adotadas futuramente para garantir padronização e evitar erros comuns.  
- **Integração Contínua (CI):** após a definição da stack, será configurado um pipeline automatizado para validação, testes e deploy contínuo.

---

# 5. Ferramentas e Tecnologias

## 5.1 Ferramentas de Desenvolvimento

Nesta fase inicial, **ainda não há um conjunto fixo de ferramentas definido**.  
Contudo, recomenda-se que os desenvolvedores utilizem:

- **Visual Studio Code** como editor padrão.  
- **Extensões sugeridas:**  
  - ESLint (análise estática de código)  
  - Prettier (formatação automática)  
  - GitLens (histórico e autoria de commits)  

Essas ferramentas podem ser ajustadas conforme a linguagem e o framework escolhidos nas próximas etapas.

---

## 5.2 Tecnologias e Frameworks

As tecnologias de backend, frontend e banco de dados **ainda não foram definidas**.  
O grupo está focado em:

- Documentar **requisitos não funcionais**.  
- Definir **fluxos arquiteturais e camadas de abstração**.  
- Especificar **interfaces e padrões de integração**.  
- Preparar o ambiente para futuras implementações com base em decisões técnicas bem fundamentadas.

> Em fases posteriores, após validação da arquitetura e dos requisitos, serão definidos os frameworks, linguagens e bibliotecas adequadas ao contexto do projeto.





---

# 6. Conclusão

Este documento serve como **guia de referência inicial** para o desenvolvimento do projeto, definindo diretrizes que garantem **organização, qualidade e consistência** em todo o processo.  
Mesmo que as tecnologias ainda não tenham sido escolhidas, a equipe já estabeleceu os **fundamentos metodológicos e arquiteturais** necessários para sustentar o avanço do projeto.

O foco nesta fase está em:
- Estruturar a **arquitetura de software**.  
- Documentar **requisitos não funcionais**, como segurança, desempenho e escalabilidade.  
- Garantir a **padronização de práticas** de desenvolvimento.  
- Preparar o ambiente para futuras implementações técnicas.  

À medida que o projeto evoluir e as decisões tecnológicas forem tomadas, este guia será atualizado com:
- As tecnologias e frameworks escolhidos;  
- As ferramentas de automação de testes e integração contínua (CI/CD);  
- Novos padrões de codificação e documentação;  
- Diretrizes para qualidade e entrega contínua.  

> Este documento deve ser mantido como uma **referência viva**, acompanhando as mudanças do projeto e garantindo que todos os membros da equipe sigam as mesmas boas práticas ao longo do desenvolvimento.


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


