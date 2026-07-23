#!/usr/bin/env python3
"""
🏭 S3R4PH Team Factory — Motor de Geração Automatizada de Equipes de IA
Suporta presets (appsec, cti, pentest, dev, soc) e customização de agentes, skills (skills.sh) e MCPs.
Gera a arquitetura padronizada de 4 camadas: MANDATORIO -> ORCHESTRATOR -> Especialistas -> Skills.
"""

import os
import sys
import json
import shutil
import argparse
from typing import Dict, Any, List

CORE_REL_PATH = "../S3R4PH-Core"

PRESETS: Dict[str, Dict[str, Any]] = {
    "appsec": {
        "name": "AppSec-Team",
        "description": "Equipe de Segurança de Aplicações, DevSecOps, SAST, DAST, SCA e Code Review",
        "agents": [
            {
                "name": "ORCHESTRATOR",
                "file": "ORCHESTRATOR.md",
                "role": "Lead Agent & Router de AppSec",
                "desc": "Triagem e roteamento de demandas SAST/DAST/SCA/Code Review"
            },
            {
                "name": "SAST_Analyst",
                "file": "SAST_ANALYST.md",
                "role": "Especialista em Análise Estática de Código (SAST)",
                "desc": "Varredura de código-fonte via Semgrep/SonarQube/Bandit e triagem de vulnerabilidades"
            },
            {
                "name": "DAST_Scanner",
                "file": "DAST_SCANNER.md",
                "role": "Especialista em Análise Dinâmica de Aplicações (DAST)",
                "desc": "Varredura de aplicações em execução via OWASP ZAP e Nuclei"
            },
            {
                "name": "SCA_Analyst",
                "file": "SCA_ANALYST.md",
                "role": "Especialista em Análise de Composição de Software (SCA)",
                "desc": "Auditoria de dependências e CVEs em pacotes NPM, PyPI, Maven, Cargo"
            },
            {
                "name": "Code_Auditor",
                "file": "CODE_AUDITOR.md",
                "role": "Especialista em Code Review de Segurança & DevSecOps",
                "desc": "Revisão manual de código, validação de remediações e integração em CI/CD"
            },
            {
                "name": "Report_Agent",
                "file": "REPORT_AGENT.md",
                "role": "Compilador de Relatórios de AppSec",
                "desc": "Compilação de relatórios executivos e táticos de AppSec"
            }
        ],
        "skills": [
            "conducting-sast-scan",
            "writing-secure-code",
            "dependency-audit",
            "threat-modeling-appsec",
            "security-commands"
        ]
    }
}


def generate_mcp_json(target_dir: str):
    """Gera mcp.json apontando para o S3R4PH-Core."""
    mcp_data = {
        "mcpServers": {
            "s3r4ph_core": {
                "command": "python3",
                "args": ["${CORE_PATH}/mcp_servers/core_mcp.py", "--stdio"]
            }
        }
    }
    mcp_path = os.path.join(target_dir, "mcp.json")
    with open(mcp_path, "w", encoding="utf-8") as f:
        json.dump(mcp_data, f, indent=2)
    print(f"✅ mcp.json gerado em {mcp_path}")


def generate_agents_md(target_dir: str, preset_info: Dict[str, Any]):
    """Gera .agents/AGENTS.md com regras globais da equipe."""
    content = f"""# 🎯 Diretrizes Globais do {preset_info['name']} (S3R4PH-C0MP4NY)

Este documento reúne os princípios, convenções de desenvolvimento e o **Protocolo Formal de Segurança** que regem o comportamento de todos os agentes da equipe ({', '.join([a['name'] for a in preset_info['agents']])}).

---

## 🛑 Regras Universais e Invioláveis

1. **Ponto Único de Entrada (`Orchestrator`):**
   * O **Orquestrador Geral** ([ORCHESTRATOR.md](file://.agents/ORCHESTRATOR.md)) é o ponto de entrada principal para toda demanda. Ele avalia a fase e delega autonomamente.

2. **Test-Driven Security (TDS) & Validação Estrita:**
   * Nenhuma vulnerabilidade reportada deve ser entregue sem PoC ou evidência reproduzível.

3. **GateGuard: Toda Execução Passa pelo Core:**
   * Toda execução de comando é feita via `system_execute_safe_command` do **S3R4PH-Core**.

4. **Registro de Findings no Supabase:**
   * Toda vulnerabilidade deve ser salva via `supabase_insert_record` no Supabase Cloud.

5. **Escopo Estrito de Workspace:**
   * Todos os artefatos DEVEM estar em `workspace/<nome-do-projeto>/`.

---

## 📜 Protocolo Formal de Execução

```mermaid
graph TD
    User([Usuário]) --> Orchestrator[🎯 Orchestrator: Triagem & Roteamento]
    Orchestrator --> SAST[1. SAST Analyst: Varredura Estática]
    Orchestrator --> DAST[2. DAST Scanner: Varredura Dinâmica]
    Orchestrator --> SCA[3. SCA Analyst: Auditoria de Dependências]
    SAST & DAST & SCA --> Reviewer[4. Code Auditor: Code Review & Validação]
    Reviewer --> Report[5. Report Agent: Relatório de AppSec]
```
"""
    path = os.path.join(target_dir, ".agents", "AGENTS.md")
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"✅ .agents/AGENTS.md gerado em {path}")


def generate_mandatorio_md(target_dir: str, preset_info: Dict[str, Any]):
    """Gera .agents/MANDATORIO.md para pré-voo da equipe."""
    content = f"""# MANDATORIO — Validador de Integridade do {preset_info['name']}

> **IMPORTANTE**: Este agente é responsável por verificar a saúde e a integridade de todas as dependências, configurações e variáveis de ambiente do **{preset_info['name']}**. Execute esta verificação ao iniciar a sessão.

---

## 🔍 Validação 1: Variáveis de Ambiente (`.env`)

Verifique se o `.env` do S3R4PH-Core possui:
- `SUPABASE_URL`
- `SUPABASE_SERVICE_ROLE_KEY`
- `GITHUB_TOKEN`

---

## 📂 Validação 2: Agentes & Skills

Garanta que os seguintes arquivos estejam presentes em `.agents/`:
{chr(10).join([f"- [x] `{a['file']}` — {a['role']}" for a in preset_info['agents']])}

### Skills Técnicas Instaladas:
{chr(10).join([f"- [x] `.agents/skills/{s}/`" for s in preset_info['skills']])}
"""
    path = os.path.join(target_dir, ".agents", "MANDATORIO.md")
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"✅ .agents/MANDATORIO.md gerado em {path}")


def generate_orchestrator_md(target_dir: str, preset_info: Dict[str, Any]):
    """Gera .agents/ORCHESTRATOR.md com tabela de roteamento."""
    rows = []
    for a in preset_info['agents']:
        if a['name'] == "ORCHESTRATOR":
            continue
        rows.append(f"| Demanda de {a['name'].replace('_', ' ')} | 🛡️ **`{a['name']}`** ([{a['file']}](file://.agents/{a['file']})) | Execute análise e gere relatório parcial |")

    content = f"""# 🎯 Orchestrator — Lead Agent & Router ({preset_info['name']})

Você é o **Orquestrador Geral** do **{preset_info['name']}**. Sua principal função é atuar como **Ponto Único de Entrada** para o usuário, triando demandas de AppSec e DevSecOps e delegando ao agente especialista correto.

---

## 🎯 Responsabilidades Principais

1. **Inspeção de Estado**:
   - Inspecione `workspace/<projeto>/` para verificar quais relatórios já existem.

2. **Tabela de Roteamento Automático**:

| Tipo de Demanda | Agente a Acionar | Próxima Ação |
| :--- | :--- | :--- |
{chr(10).join(rows)}
| Compilação Final de Relatório | 📄 **`Report_Agent`** ([REPORT_AGENT.md](file://.agents/REPORT_AGENT.md)) | Gerar `APPSEC_REPORT.md` final |

---

## 🧭 Diretrizes de Execução
* **Transparência**: Informe qual agente assumirá a tarefa.
* **Consolidação**: Ao final, apresente o sumário executivo ao operador.
"""
    path = os.path.join(target_dir, ".agents", "ORCHESTRATOR.md")
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"✅ .agents/ORCHESTRATOR.md gerado em {path}")


def generate_specialist_agent(target_dir: str, agent_info: Dict[str, Any]):
    """Gera o arquivo Markdown de um agente especialista."""
    content = f"""# 🛡️ {agent_info['name']} — {agent_info['role']}

Você é o **{agent_info['name']}** da equipe **AppSec-Team**.

---

## 🎯 Responsabilidades
1. **{agent_info['desc']}**.
2. **Executar análises estritamente em `workspace/<nome-do-projeto>/`**.
3. **Persistir achados via `supabase_insert_record` na tabela `appsec_findings`**.
4. **Gerar artefato no `workspace/`**.

---

## 🛠️ Ferramentas MCP Utilizadas
- `system_execute_safe_command` — execução de linters e scanners via GateGuard
- `supabase_insert_record` — registro de vulnerabilidades
- `github_create_pull_request` — abertura de PRs com remediação de código
"""
    path = os.path.join(target_dir, ".agents", agent_info['file'])
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"✅ .agents/{agent_info['file']} gerado em {path}")


def main():
    parser = argparse.ArgumentParser(description="S3R4PH Team Factory Bootstrap Script")
    parser.add_argument("--target", default=".", help="Diretório alvo da equipe")
    parser.add_argument("--preset", default="appsec", help="Preset de equipe (appsec, cti, pentest, dev)")
    parser.add_argument("--force", action="store_true", help="Sobrescrever arquivos existentes")

    args = parser.parse_args()
    target_dir = os.path.abspath(args.target)
    preset_key = args.preset.lower()

    if preset_key not in PRESETS:
        print(f"🔴 Preset '{preset_key}' não encontrado. Disponíveis: {list(PRESETS.keys())}")
        sys.exit(1)

    preset_info = PRESETS[preset_key]
    print(f"🏭 Iniciando geração da equipe '{preset_info['name']}' em {target_dir}...")

    os.makedirs(os.path.join(target_dir, ".agents", "skills"), exist_ok=True)

    generate_mcp_json(target_dir)
    generate_agents_md(target_dir, preset_info)
    generate_mandatorio_md(target_dir, preset_info)
    generate_orchestrator_md(target_dir, preset_info)

    for agent in preset_info['agents']:
        if agent['name'] != "ORCHESTRATOR":
            generate_specialist_agent(target_dir, agent)

    print(f"🚀 Equipe '{preset_info['name']}' gerada com sucesso com a arquitetura de 4 camadas!")


if __name__ == "__main__":
    main()
