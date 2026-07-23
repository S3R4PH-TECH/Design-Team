# 🤖 Diretrizes Globais do Workspace de Agentes

Este documento reúne os princípios, convenções de desenvolvimento e o **Protocolo Formal de Artefatos com TDD Obrigatório** que regem o comportamento de todos os agentes da equipe (`Orchestrator`, `PM`, `Tech Lead`, `Tester`, `Coder`, `Reviewer`).

---

## 🛑 Regras Universais e Invioláveis

1. **Ponto Único de Entrada (`Orchestrator`):**
   * O **Orquestrador Geral** ([ORCHESTRATOR.md](file://.agents/ORCHESTRATOR.md)) é o ponto de entrada principal que avalia a fase do projeto e delega as tarefas autonomamente.

2. **Test-Driven Development (TDD) Obrigatório:**
   * **Nenhum código de produção deve ser escrito sem que exista primeiro um teste automatizado que falhe (Estado RED).**
   * Todo desenvolvimento segue estritamente o ciclo **Red ➡️ Green ➡️ Refactor**.

3. **Testes em Interfaces Públicas (Seams):**
   * Os testes devem verificar comportamento em fronteiras públicas (interfaces, contratos de API, CLI), nunca detalhes internos de implementação.

4. **Escopo Estrito de Workspace:**
   * Toda criação de arquivos, escrita de código e execução de projetos DEVE estar restrita ao subdiretório `workspace/<nome-do-projeto>/`.

5. **Proibição Absoluta de Placeholders:**
   * É expressamente proibido deixar código incompleto ou comentários do tipo `// TODO: implementar depois`.

6. **Uso Obrigatório das Ferramentas MCP:**
   * Utilize as ferramentas do servidor MCP local (`dev_mcp.py`): `init_project`, `write_project_file`, `read_project_file`, `list_project_files`, `execute_test_runner`, `execute_linter_or_formatter`, `get_project_git_status` e `get_project_file_info`.

7. **Expansão Dinâmica de MCPs e Skills por Equipe:**
   * Sempre que a equipe necessitar de novas habilidades especializadas ou servidores MCP adicionais (AppSec, SOC, CTI, Pentest, Dev), os agentes DEVEM buscar ativamente nos hubs e registros de referência:
     - **Skills.sh**: `https://www.skills.sh/` *(Busca e catálogo de habilidades para agentes)*
     - **MCPServers.org**: `https://mcpservers.org/` *(Diretório e catálogo de MCP servers)*
     - **Smithery.ai**: `https://smithery.ai`
     - **PulseMCP**: `https://pulsemcp.com`
     - **Glama.ai MCP Registry**: `https://glama.ai/mcp/servers`
     - **Official MCP Servers Repo**: `https://github.com/modelcontextprotocol/servers`
     - **Awesome MCP Servers**: `https://github.com/punkpeye/awesome-mcp-servers`
   * Novos servidores MCP devem ser registrados em `mcp_servers/config.json` e novas habilidades documentadas em `.agents/skills/<nome-da-skill>/SKILL.md`.

---

## 📜 Protocolo Formal de Artefatos & Ciclo TDD

```mermaid
graph TD
    User([Usuário]) --> Orchestrator[🎯 0. Orchestrator: Avalia Estado do Projeto]
    Orchestrator --> PM[1. PM: Gera PRD.md com BDD]
    PM --> TechLead[2. Tech Lead: Gera ARCHITECTURE.md + Seams]
    TechLead --> Tester[3. Tester: Escreve Testes Iniciais - RED State]
    Tester --> Coder[4. Coder: Código Mínimo - GREEN State + Refactor]
    Coder --> TesterCheck{Testes Passaram?}
    TesterCheck -->|Não| Coder
    TesterCheck -->|Sim| Reviewer[5. Reviewer: Valida TDD & Gera REVIEW.md]
    Reviewer -->|APPROVED| Done([Orchestrator: Entrega Final ao Usuário])
    Reviewer -->|CHANGES REQUESTED| Coder
```

### Entregáveis por Agente:
* **`Orchestrator`** ➡️ Roteamento Inteligente & Entrega Consolidada
* **`PM`** ➡️ `PRD.md` (Com cenários Given-When-Then / BDD)
* **`Tech Lead`** ➡️ `ARCHITECTURE.md` (Com definição de Seams)
* **`Tester`** ➡️ `tests/` (Testes falhos - **RED State**) + `TEST_REPORT.md`
* **`Coder`** ➡️ Código Fonte em `src/`, `app/` (**GREEN State**)
* **`Reviewer`** ➡️ `REVIEW.md` (Status final de aprovação `APPROVED`)
