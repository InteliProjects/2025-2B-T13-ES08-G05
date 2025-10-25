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


# Sumário

- [1. Introdução](#1-introdução)
  - [1.1 Objetivo do Documento](#11-objetivo-do-documento)
- [2. Política de Branches](#2-política-de-branches)
  - [2.1 Visão Geral do Gitflow](#21-visão-geral-do-gitflow)
  - [2.2 Estrutura de Branches](#22-estrutura-de-branches)
  - [2.3 Diretrizes de Uso das Branches](#23-diretrizes-de-uso-das-branches)
  - [2.4 Proteção de Branches no GitHub](#24-Proteção-de-Branches-no-GitHub)
- [3. Políticas de Commit](#3-políticas-de-commit)
- [4. Política de Push e Pull Requests](#4-política-de-push-e-pull-requests)
  - [4.1 Regras de Merge](#41-Regras-de-Merge)
- [5. Infraestrutura como Código](#5-infraestrutura-como-código)
- [6. Gestão de Arquivos Sensíveis](#6-gestao-de-arquivos-sensiveis)
- [7. Política de Rollback](#7-política-de-rollback)
- [8. Registro de Variáveis de Ambiente](#8-registro-de-variaveis-de-ambiente)
- [Referências](#referências)

# 1. Introdução
&nbsp;&nbsp;&nbsp;&nbsp;O controle de versão é um aspecto fundamental no desenvolvimento de software, pois permite que equipes trabalhem simultaneamente no mesmo projeto, mantendo a organização e a rastreabilidade das mudanças. Para garantir um fluxo de trabalho eficiente, utilizamos o Git como sistema de versionamento e adotamos o modelo Gitflow para gerenciar as branches do projeto.

&nbsp;&nbsp;&nbsp;&nbsp;Este documento apresenta diretrizes para o uso do Git dentro da equipe, abordando boas práticas relacionadas à estrutura de branches, convenções de commits e processos de pull requests.

## 1.1 Objetivo do Documento
&nbsp;&nbsp;&nbsp;&nbsp;Este documento tem como objetivo definir regras e padrões para o uso do Git, garantindo que o código seja versionado de forma organizada, segura e eficiente. Com isso, busca-se minimizar conflitos entre desenvolvedores, facilitar a colaboração e melhorar a rastreabilidade das alterações no código.

&nbsp;&nbsp;&nbsp;&nbsp;Seguir essas diretrizes assegura que todos os membros da equipe estejam alinhados com as melhores práticas de desenvolvimento, mantendo um fluxo de trabalho padronizado e estruturado.

# 2. Política de Branches
A padronização no nome das branches é essencial para manter o repositório organizado, facilitar a identificação do propósito de cada branch e otimizar a colaboração entre os membros do time.

## 2.1 Visão Geral do Gitflow
&nbsp;&nbsp;&nbsp;&nbsp;O Gitflow é um modelo de fluxo de trabalho baseado em branches que organiza o desenvolvimento de software de forma estruturada. Ele define um conjunto de regras sobre como as branches devem ser criadas, utilizadas e integradas, permitindo que o código seja desenvolvido de maneira controlada e escalável.

&nbsp;&nbsp;&nbsp;&nbsp;Esse modelo separa o desenvolvimento em diferentes tipos de branches, cada uma com um propósito específico, garantindo que novas funcionalidades sejam desenvolvidas sem impactar diretamente o código de produção. Além disso, ele facilita a manutenção do código ao definir processos claros para correção de bugs, implementação de novas features e lançamentos de versões.

&nbsp;&nbsp;&nbsp;&nbsp;Ao seguir o Gitflow, a equipe pode colaborar de forma eficiente, garantindo que as mudanças sejam revisadas e testadas antes de serem integradas ao código principal.

## 2.2 Estrutura de Branches
Padrão de Nomenclatura das Branches:

- `main`: Contém o código pronto para produção.
- `develop`: Integração contínua das novas funcionalidades em desenvolvimento.
- `feat/[nome-da-feature]`: Para desenvolvimento de novas funcionalidades. Exemplo: feature/integracao-api
- `bugfix/[nome-do-bug]`: Para correção de bugs. Exemplo: bugfix/corrige-login
- `release/[versao]`: Preparação para lançamento de uma nova versão. Exemplo: release/v1.0.0
- `hotfix/[nome-do-hotfix]`: Correção urgente diretamente na produção. Exemplo: hotfix/corrige-bug-em-producao
- `docs/[nome-da-edição]`: Correção ou adição de alguma seção ou texto da documentação do projeto.
- `test/[nome-do-teste]`: Para testes do código seja em qualquer parte dele.

## 2.3 Diretrizes de Uso das Branches

- **Criação de Branches de Feature**:  
  - Cada nova funcionalidade deve ser desenvolvida em uma branch de feature criada a partir da branch `develop`.  
  - A nomeação das branches de features deve seguir o padrão: `feat/[nome-da-feature]`.

- **Integração de Features**:  
  - Todas as novas funcionalidades devem ser integradas na branch `develop` através de **pull requests**.

- **Proteção da Branch Main**:  
  - **Commits diretos** na branch `main` são **proibidos**.  
  - A branch está protegida via regras no GitHub, exigindo *Pull Requests* com ao menos uma revisão aprovada e a aprovação de testes automatizados antes do merge. Push direto foi desabilitado, inclusive para administradores.


- **Branches de Hotfix**:  
  - Branches de hotfix devem ser criadas a partir da branch `main` para corrigir problemas críticos em produção.  
  - A nomeação das branches de hotfix deve seguir o padrão: `hotfix/[nome-do-hotfix]`.

## 2.4 Proteção de Branches no GitHub

Para garantir a segurança do repositório, serão aplicadas regras de proteção nas branches principais:

### Branch **main**:

A branch `main`, será protegida contra alterações diretas para evitar que mudanças não revisadas sejam aplicadas. A proteção foi configurada da seguinte forma no GitHub:

- **Proibição de push direto:** todos os colaboradores são impedidos de enviar alterações diretamente para a `main`.
- **Obrigatoriedade de Pull Requests (PRs):** todas as mudanças devem ser feitas por meio de PRs, oriundos de branches secundárias (como `release/*` ou `hotfix/*`), respeitando o fluxo do GitFlow.
- **Revisão obrigatória:** é exigida ao menos uma revisão de outro membro do time antes que o PR possa ser mesclado na `main`.
- **Status de verificação obrigatórios:** o merge só será permitido após a aprovação de todos os testes e validações automáticas (CI).



# 3. Políticas de Commit
Integrar "Conventional Commits" nas políticas de commit ajuda a manter um histórico de commits claro e estruturado, facilitando a automação de processos como geração de changelogs e versionamento semântico.

As mensagens de commit devem seguir o padrão de Conventional Commits para garantir clareza e consistência.

Formato: [Tipo][Escopo opcional]: Mensagem clara e descritiva.

Os tipos devem ser:

- `feat`: Uma nova funcionalidade para o usuário.
- `fix`: Correção de bug.
- `docs`: Mudanças na documentação.
- `style`: Mudanças que não afetam o significado do código (espaços em branco, formatação, etc.).
- `refactor`: Uma mudança de código que não corrige um bug nem adiciona uma funcionalidade.
- `test`: Adição ou correção de testes.
- `chore`: Atualizações de tarefas de build ou ferramentas auxiliares e bibliotecas, como a geração de documentação.

Exemplo de commit: `feat(auth):` *add login feature with JWT*

**Proibido**:
- O uso de emojis nas mensagens de commit, e commits com mensagens vagas como "melhorias" ou "atualizações".

**IMPORTANTE!**
- Realizar commits frequentes (diários) para facilitar o rastreamento de mudanças e a colaboração.

# 4. Política de Push e Pull Requests

**Pull Requests**:

&emsp;&emsp;Solicitações feitas por membros da equipe para mesclar suas alterações em uma branch de desenvolvimento principal. Eles fornecem uma maneira de revisar, discutir e aprovar as alterações antes de serem mescladas no código principal. *Pull requests* também podem ser usados para iniciar discussões e colaboração entre membros da equipe.

**Título**: resume sobre o que é o pull request.

**Template**
ÁREA DO PROJETO | tema do PR

Exemplo:
- BACK | user middleware

**Descrição**: Explica o que contém no pull request.
## **Padronização na Descrição dos Pull Requests:**
Todos os Pull Requests devem seguir o seguinte formato padronizado:
```

**📌 Título do Pull Request**
Breve descrição da mudança

**🔍 Descrição**
* O que foi feito?
* Por que foi necessário? (Ex: "Para corrigir o bug X, que afetava a funcionalidade Y")
* Algum detalhe importante sobre a implementação?

**🆕 Changelog**
* ✨ [Feature] Breve descrição da nova funcionalidade
* 🐛 [Fix] Breve descrição do bug corrigido
* ♻️ [Refactor] Breve descrição da melhoria de código
* 📝 [Docs] Atualização de documentação relevante
* 🔧 [Config] Ajuste de configuração

**✅ Checklist**
* Código segue os padrões do projeto
* Testes foram adicionados ou atualizados
* Documentação foi atualizada (se necessário)
* Nenhuma breaking change foi introduzida

**🚀 Como testar**
1. Passo a passo para testar as alterações
2. Caso necessário, comandos para rodar testes

**📌 Issue relacionada**
Ex: Closes #123

**📸 Screenshots (se aplicável)**

```

**Políticas de Push**:
- Não é permitido fazer push diretamente para a main ou develop.
- Todas as contribuições devem ser feitas via branches e submetidas por meio de pull requests.

**Regras de Push**:
- Todo código deve passar por revisão de código por pares antes de ser mergeado.
- A revisão só deve ser aprovada se os testes automatizados forem bem-sucedidos e os critérios de qualidade (cobertura de testes, análise de código) forem atendidos.

**Revisão por Pares - Critério de Aprovação**:
- O pull request deve ser revisado por, no mínimo, uma pessoa.
- A revisão de código deve considerar: 
  - Está funcional e resolve o problema proposto.
  - Passou em todos os testes automatizados.
  - Cobertura mínima de testes (60% ou mais). 
  - Verificação de boas práticas de código.
  - Não introduz duplicidade de código.
- Após a aprovação, a branch deve ser mergeada na develop e o pull request pode ser fechado. 
- O Scrum Master da Sprint é responsável por subir os artefatos para a `main` ao final da Sprint.

## 4.1 Regras de Merge

- **Merge para `main`:**  
  - O merge só pode ser realizado a partir da branch `release`.

- **Merge para `develop`:**  
  - O merge deve ser feito exclusivamente através de **pull requests revisados e aprovados**.

- **Remoção de Branches:**  
  - As branches `feature`, `bugfix` e `hotfix` devem ser removidas após o merge.

## 5. Infraestrutura como Código

- **Uso Obrigatório do Docker**:  
  - O Docker deve ser utilizado de forma obrigatória para padronizar os ambientes de desenvolvimento e produção.

- **Arquivos na Raiz do Repositório**:  
  - Incluir os seguintes arquivos na raiz do repositório:  
    - **Dockerfile(s)**: Para o build de aplicações e serviços.  
    - **.dockerignore**: Para excluir arquivos desnecessários do contexto de build.  
    - **docker-compose.yml**: Para orquestrar múltiplos serviços/containers localmente.

- **Customização dos Serviços/Contêineres**:  
  - Cada serviço/contêiner deve possuir seu próprio **Dockerfile** customizável, se necessário.

- **Funcionamento do Docker Compose**:  
  - O **docker-compose.yml** deve ser configurado para permitir que toda a stack do sistema seja executada localmente com um único comando: **`docker-compose up`**.

## 6. Gestão de Arquivos Sensíveis
- **Uso Obrigatório do `.gitignore`:**  
  - Deve ser bem configurado para bloquear:  
    - Arquivos contendo **senhas, segredos ou informações sensíveis**.  
    - Arquivos de configuração individuais (por exemplo: `.env`, configs locais, etc.).

- **Explicação/Documentação das Configurações:**  
  - Deve haver uma explicação/documentação clara sobre as diferenças entre os arquivos de configuração:  
    - Locais (ex.: `.env.local`).  
    - De desenvolvimento (ex.: `.env.dev`).  
    - De produção (ex.: `.env.prod`).

- **Proteção de Dados Sensíveis:**  
  - Nunca commitar **dados sensíveis** ou **credenciais** diretamente no repositório.

## 7. Política de Rollback
- **Documentar o Processo Básico**:  
  - Deve-se documentar o processo básico para rollback de uma release defeituosa.

- **Passos Mínimos Recomendados**:  
  - **Identificar Rapidamente a Versão Estável Anterior**: Localizar a tag, release ou commit da última versão estável.  
  - **Criar uma Branch ou Selecionar a Tag da Versão**: Restaurar a versão estável a partir da tag identificada.  
  - **Realizar o Deploy da Versão Estável**: Seguir o procedimento padrão do time para realizar o deploy dessa versão.  
  - **Comunicar o Time e Stakeholders**: Informar o time técnico e os stakeholders sobre a reversão e os motivos da ação.

- **Registro dos Procedimentos**:  
  - Deixar esses procedimentos registrados no repositório (ex.: **docs/rollback.md**).

## 8. Registro de Variáveis de Ambiente
- Obrigatório manter um arquivo .env.example documentando todas as variáveis de ambiente exigidas pela aplicação.
- O arquivo deve listar todas as keys (sem valores reais/sensíveis) e breve explicação de cada variável.
- Todos os membros devem usar esse exemplo para criar seus próprios arquivos .env locais.
- Exemplo:
  - DB_HOST= # Endereço do banco de dados
  - DB_USER= # Usuário do banco
  - DB_PASS= # Senha do banco (NUNCA commitada)
  - SECRET_KEY= # Chave secreta do sistema

# Referências
- Conventional Commits: https://www.conventionalcommits.org/en/v1.0.0/
- GitFlow: https://nvie.com/posts/a-successful-git-branching-model/
- Gitihub/iuricode: https://github.com/iuricode/padroes-de-commits
- Docker (documentação oficial): https://docs.docker.com/
- Best Practices for Writing Dockerfiles: https://docs.docker.com/develop/develop-images/dockerfile_best-practices/
- Docker Compose (documentação oficial): https://docs.docker.com/compose/
- .dockerignore Reference: https://docs.docker.com/engine/reference/builder/#dockerignore-file
- .gitignore (documentação oficial): https://git-scm.com/docs/gitignore
- gitignore.io (gerador de .gitignore para diferentes stacks): https://www.toptal.com/developers/gitignore/
- Handling secrets in Git repos (GitHub Guide): https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/creating-and-storing-encrypted-secrets
- Creating a pull request template for your repository: https://docs.github.com/en/communities/using-templates-to-encourage-useful-issues-and-pull-requests/creating-a-pull-request-template-for-your-repository
- Exemplo de Checklists para PRs: https://github.com/othneildrew/Best-README-Template#pull-request-template
- Best Practices for Rollbacks (Atlassian): https://www.atlassian.com/continuous-delivery/principles/rollback-strategies
- How to Use Git Revert and Git Reset: https://www.git-tower.com/learn/git/faq/git-reset-vs-revert/
- 12 Factor App: Config: https://12factor.net/config
- Dotenv (Exemplo e uso de arquivos .env): https://github.com/motdotla/dotenv#usage
