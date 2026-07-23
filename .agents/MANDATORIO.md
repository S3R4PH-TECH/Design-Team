# MANDATORIO — Validador de Integridade do Workspace

> **IMPORTANTE**: Este documento define as checagens obrigatórias de integridade e pré-requisitos do ambiente antes da execução de tarefas pelos Agentes de IA.

---

## 🔍 Validação 1: Pré-voo e Variáveis de Ambiente (`.env`)

Antes de iniciar qualquer ciclo de trabalho ou automação:
1. Verifique se o arquivo `.env` existe na raiz do workspace. Se não existir, instancie-o a partir do `.env.example`.
2. Valide as dependências de sistema usando o script de diagnóstico:
   ```bash
   python3 scripts/doctor.py
   ```

---

## 📂 Validação 2: Caminhos e Estruturas Fundamentais

Garanta que as seguintes estruturas estejam intactas:

1. **Diretório do Servidor MCP**:
   * Arquivo principal: `mcp_servers/dev_mcp.py`
   * Arquivo de configuração: `mcp_servers/config.json`
2. **Diretório de Projetos**:
   * Todos os subprojetos desenvolvidos pelos agentes devem residir isoladamente dentro do diretório `workspace/`.
3. **Catálogo de Habilidades (Skills)**:
   * As habilidades disponíveis no diretório `.agents/skills/` devem ser estritamente consultadas antes da escrita de especificações ou código.
4. **Interceptador de Segurança (GateGuard)**:
   * O script `gateguard/interceptor.py` deve estar presente para auditoria e bloqueio de comandos destrutivos acidentais.

---

## 🌐 Validação 3: Expansão de MCPs e Habilidades da Equipe

Quando um agente detectar necessidade de ferramentas ou habilidades ainda não instaladas para a equipe (AppSec, SOC, CTI, Pentest, Dev):
1. **Consultar Hubs e Registros Oficiais**:
   * **Skills.sh**: `https://www.skills.sh/`
   * **MCPServers.org**: `https://mcpservers.org/`
   * **Smithery.ai**: `https://smithery.ai`
   * **PulseMCP**: `https://pulsemcp.com`
   * **Glama.ai MCP Registry**: `https://glama.ai/mcp/servers`
   * **Official MCP Servers**: `https://github.com/modelcontextprotocol/servers`
   * **Awesome MCP Servers**: `https://github.com/punkpeye/awesome-mcp-servers`
2. **Instalação e Registro**:
   * Registre o novo MCP server em `mcp_servers/config.json`.
   * Crie a especificação da nova habilidade em `.agents/skills/<nome-da-skill>/SKILL.md`.
