# 🏭 Agent Workspace Factory & Template

Repositório modelo (**Team Factory Skeleton**) de alta performance para a **geração rápida de novas Equipes de Agentes de IA** (como **`AppSec-Team`**, **`SOC-Team`**, **`CTI-Team`**, **`Dev-Team`**, **`Pentesters-Team`**), regidos por **Test-Driven Development (TDD)**, **Governança de Integridade Inviolável** e integrados via **Model Context Protocol (MCP)**.

---

## 🏭 Fábrica de Equipes (Multi-Team Presets)

Com o script de bootstrap CLI (`scripts/bootstrap.py`), você pode gerar e instanciar workspaces completos para qualquer equipe em segundos:

```bash
# 1. Gerar a próxima equipe de Segurança de Aplicações (AppSec-Team)
python3 scripts/bootstrap.py --target ../AppSec-Team --preset appsec

# 2. Gerar a futura equipe de Operações de Segurança (SOC-Team)
python3 scripts/bootstrap.py --target ../SOC-Team --preset soc

# 3. Gerar a equipe de Cyber Threat Intelligence (CTI-Team)
python3 scripts/bootstrap.py --target ../CTI-Team --preset cti

# 4. Gerar a equipe de Penetration Testing (Pentesters-Team)
python3 scripts/bootstrap.py --target ../Pentesters-Team --preset pentest

# 5. Gerar a equipe principal de Engenharia de Software (Dev-Team)
python3 scripts/bootstrap.py --target ../Dev-Team --preset dev
```

---

## 📁 Estrutura do Template Modular

* **`.agents/`**: 
  * **Personas Globais e Especializadas** ([personas/](file://.agents/personas/)): SDLC (`PM`, `TECH_LEAD`, `TESTER`, `CODER`, `REVIEWER`), AppSec (`APPSEC_LEAD`, `THREAT_MODELER`, `SAST_DAST_SPECIALIST`), SOC (`SOC_LEAD`, `INCIDENT_RESPONDER`, `DETECTION_ENGINEER`), CTI (`CTI_ANALYST`, `THREAT_HUNTER`, `INTEL_REPORTER`), Pentest (`MAINTAINER`).
  * **Diretrizes Mandatórias de Integridade**: [MANDATORIO.md](file://.agents/MANDATORIO.md), [AGENTS.md](file://.agents/AGENTS.md) e [ORCHESTRATOR.md](file://.agents/ORCHESTRATOR.md).
  * **Catálogo de Presets** ([presets/](file://.agents/presets/)): `dev.json`, `appsec.json`, `soc.json`, `cti.json`, `pentest.json`.
  * **Catálogo de Habilidades** ([skills/](file://.agents/skills/)): `clean-code`, `tdd`, `testing-practices`, `to-spec`, `mitre-attack-mapping`, `sigma-yara-validation`, `stix21-generation`, `ioc-enrichment-extraction`, `security-commands`.
* **`mcp_servers/`**: Servidor MCP local em Python ([dev_mcp.py](file://mcp_servers/dev_mcp.py)) com ferramentas completas de SDLC, CTI, Validações e Segurança, mais o orquestrador multi-server ([config.json](file://mcp_servers/config.json)).
* **`gateguard/`**: Interceptador e guardrail de segurança ([interceptor.py](file://gateguard/interceptor.py) + [rules.json](file://gateguard/rules.json)) para evitar execução acidental de comandos destrutivos.
* **`scripts/`**: Gerador de equipes ([bootstrap.py](file://scripts/bootstrap.py)) e utilitário de diagnóstico pré-voo ([doctor.py](file://scripts/doctor.py)).
* **`tests/`**: Suíte de testes unitários automatizados ([test_dev_mcp.py](file://tests/test_dev_mcp.py)) para garantir a integridade do template.
* **`workspace/`**: Subdiretório isolado onde os projetos das equipes são inicializados e desenvolvidos.

---

## 🔄 Fluxo de Trabalho e Orquestração (Multi-Equipes)

```mermaid
graph TD
    User([Usuário]) --> Doctor[🩺 scripts/doctor.py: Checagem do Ambiente]
    Doctor --> Bootstrap[🚀 scripts/bootstrap.py: Instancia Preset de Equipe]
    Bootstrap --> Orchestrator[🎯 Orchestrator: Avalia Estado do Projeto em workspace/]
    Orchestrator --> TeamRole{Qual a Equipe Gerada?}
    TeamRole -->|Dev| SDLCWorkflow[PM ➡️ Tech Lead ➡️ Tester RED ➡️ Coder GREEN ➡️ Reviewer]
    TeamRole -->|AppSec| AppSecWorkflow[Threat Modeler ➡️ SAST/DAST Specialist ➡️ AppSec Lead ➡️ Reviewer]
    TeamRole -->|SOC| SOCWorkflow[Incident Responder ➡️ Detection Engineer ➡️ SOC Lead]
    TeamRole -->|CTI| CTIWorkflow[OSINT Investigator ➡️ CTI Analyst ➡️ Threat Hunter ➡️ Intel Reporter]
    SDLCWorkflow --> Reviewer[🛡️ Reviewer: Audit & REVIEW.md]
    AppSecWorkflow --> Reviewer
    SOCWorkflow --> Reviewer
    CTIWorkflow --> Reviewer
    Reviewer -->|APPROVED| Done([🏁 Entregável Consolidado ao Usuário])
```

---

## ⚡ Como Inicializar e Usar Este Template

### 1. Diagnóstico e Pré-requisitos
Execute o relatório do *Doctor* para validar se o seu sistema possui todas as ferramentas instaladas:
```bash
python3 scripts/doctor.py
```

### 2. Configurar Variáveis de Ambiente e MCP
Copie o exemplo de variáveis de ambiente e instale as dependências:
```bash
cp .env.example .env
pip install -r mcp_servers/requirements.txt
```

### 3. Gerar uma Nova Equipe
Instancie a nova equipe desejada utilizando o script `scripts/bootstrap.py`:
```bash
python3 scripts/bootstrap.py --target ../AppSec-Team --preset appsec
```

---

## 🛠️ Ferramentas MCP Disponíveis para a IA

O servidor MCP local (`dev_mcp.py`) disponibiliza as seguintes ferramentas utilitárias:
* **Gerenciamento de Projetos SDLC**: `init_project`, `write_project_file`, `read_project_file`, `list_project_files`, `execute_test_runner`, `execute_linter_or_formatter`, `get_project_git_status`, `get_project_file_info`.
* **Segurança, AppSec e CTI**: `validate_sigma_rule`, `validate_yara_rule`, `validate_stix_bundle`, `defang_iocs`, `generate_google_dorks`, `check_http_security_headers`, `add_domain_to_scope`, `verify_target_in_scope`, `search_vulnerability_taxonomy`.

---

## 🌐 Busca e Expansão Dinâmica de MCPs & Skills por Equipe

O template instrui os Agentes de IA a consultar ativamente os principais hubs e registros oficiais para descobrir e instalar ferramentas MCP e habilidades técnicas especializadas para a equipe gerada:

* **Skills.sh**: [skills.sh](https://www.skills.sh/)
* **MCPServers.org**: [mcpservers.org](https://mcpservers.org/)
* **Smithery.ai**: [smithery.ai](https://smithery.ai)
* **PulseMCP**: [pulsemcp.com](https://pulsemcp.com)
* **Glama.ai MCP Registry**: [glama.ai/mcp/servers](https://glama.ai/mcp/servers)
* **Official Model Context Protocol Servers**: [github.com/modelcontextprotocol/servers](https://github.com/modelcontextprotocol/servers)
* **Awesome MCP Servers**: [github.com/punkpeye/awesome-mcp-servers](https://github.com/punkpeye/awesome-mcp-servers)

Novos servidores MCP descobertos devem ser adicionados ao arquivo `mcp_servers/config.json` e novas habilidades salvas no catálogo `.agents/skills/`.

---

## 🤖 Automação no GitHub (GitHub Actions & Template Repo)

Ao criar um novo repositório no GitHub a partir deste template (**"Use this template"**), o workflow automatizado [bootstrap-team.yml](file://.github/workflows/bootstrap-team.yml) permite a inicialização automática via GitHub Actions:

1. No repositório gerado no GitHub, vá em **Actions** ➡️ **"🏭 Auto Bootstrap & Install Team MCPs & Skills"**.
2. Escolha o preset da equipe (`appsec`, `soc`, `cti`, `pentest`, `dev` ou `all`).
3. Opcionalmente informe pacotes MCP remotos ou URLs Git de skills para download e instalação automática.
4. Clique em **Run workflow**. O GitHub Action configurará as personas, unificará o `config.json` e fará o commit automatizado no repositório!
