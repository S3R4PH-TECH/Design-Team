#!/usr/bin/env python3
"""
🏭 S3R4PH Team Factory — Motor de Geração Automatizada de Equipes de IA
Suporta presets predefinidos E criação 100% dinâmica de QUALQUER equipe personalizada (ex: Purple-Team, GRC-Team, CloudSec).
Gera a arquitetura padronizada de 4 camadas: MANDATORIO -> ORCHESTRATOR -> Especialistas -> Skills.
"""

import os
import sys
import json
import shutil
import argparse
from typing import Dict, Any, List

PRESETS: Dict[str, Dict[str, Any]] = {
    "appsec": {
        "name": "AppSec-Team",
        "description": "Equipe de Segurança de Aplicações, DevSecOps, SAST, DAST, SCA e Code Review",
        "agents": [
            {"name": "ORCHESTRATOR", "file": "ORCHESTRATOR.md", "role": "Lead Agent & Router de AppSec", "desc": "Triagem e roteamento de demandas SAST/DAST/SCA/Code Review"},
            {"name": "SAST_Analyst", "file": "SAST_ANALYST.md", "role": "Especialista em Análise Estática de Código (SAST)", "desc": "Varredura de código-fonte via Semgrep/SonarQube/Bandit e triagem"},
            {"name": "DAST_Scanner", "file": "DAST_SCANNER.md", "role": "Especialista em Análise Dinâmica (DAST)", "desc": "Varredura de aplicações em execução via OWASP ZAP e Nuclei"},
            {"name": "SCA_Analyst", "file": "SCA_ANALYST.md", "role": "Especialista em Análise de Composição de Software (SCA)", "desc": "Auditoria de dependências e CVEs em pacotes NPM, PyPI, Maven"},
            {"name": "Code_Auditor", "file": "CODE_AUDITOR.md", "role": "Especialista em Code Review de Segurança", "desc": "Revisão manual de código, validação de remediações e integração CI/CD"},
            {"name": "Report_Agent", "file": "REPORT_AGENT.md", "role": "Compilador de Relatórios de AppSec", "desc": "Compilação de relatórios executivos e táticos de AppSec"}
        ],
        "skills": ["conducting-sast-scan", "writing-secure-code", "dependency-audit", "threat-modeling-appsec", "security-commands"]
    },
    "purple": {
        "name": "Purple-Team",
        "description": "Equipe de Segurança Integrada (Purple Teaming), Simulação de Adversários e Emulação de Defesa",
        "agents": [
            {"name": "ORCHESTRATOR", "file": "ORCHESTRATOR.md", "role": "Lead Agent & Router de Purple Team", "desc": "Triagem e coordenação de exercícios de Purple Teaming"},
            {"name": "Red_Operator", "file": "RED_OPERATOR.md", "role": "Simulador de Ataques e Adversários", "desc": "Execução controlada de TTPs e payloads para testar defesas"},
            {"name": "Blue_Defender", "file": "BLUE_DEFENDER.md", "role": "Analista de Detecção e Resposta", "desc": "Validação de visibilidade, telemetria e criação de regras de detecção"},
            {"name": "Attack_Simulator", "file": "ATTACK_SIMULATOR.md", "role": "Engenheiro de Emulação de Ameaças (BAS)", "desc": "Automação de cenários de ataque via Atomic Red Team / Caldera"},
            {"name": "Purple_Reporter", "file": "PURPLE_REPORTER.md", "role": "Compilador de Relatórios Purple Team", "desc": "Compilação do relatório de lacunas de detecção e matriz de mitigação"}
        ],
        "skills": ["mitre-attack-mapping", "sigma-yara-validation", "pentest-exploitation", "cti-report-template", "security-commands"]
    }
}


def parse_custom_agents(agents_str: str) -> List[Dict[str, Any]]:
    """Converte uma string delimitada por vírgula em lista de agentes especialistas."""
    agent_names = [a.strip() for a in agents_str.split(",") if a.strip()]
    agents_list = [
        {"name": "ORCHESTRATOR", "file": "ORCHESTRATOR.md", "role": "Lead Agent & Router", "desc": "Triagem e roteamento de demandas"}
    ]
    for name in agent_names:
        clean_name = name.replace(" ", "_")
        if clean_name.upper() == "ORCHESTRATOR":
            continue
        agents_list.append({
            "name": clean_name,
            "file": f"{clean_name.upper()}.md",
            "role": f"Especialista em {clean_name.replace('_', ' ')}",
            "desc": f"Execução de análises especializadas de {clean_name.replace('_', ' ')}"
        })
    agents_list.append({
        "name": "Report_Agent", "file": "REPORT_AGENT.md", "role": "Compilador de Relatórios", "desc": "Compilação do relatório consolidado da equipe"
    })
    return agents_list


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


def generate_agents_md(target_dir: str, team_info: Dict[str, Any]):
    """Gera .agents/AGENTS.md com regras globais da equipe."""
    agent_names = [a['name'] for a in team_info['agents']]
    content = f"""# 🎯 Diretrizes Globais do {team_info['name']} (S3R4PH-C0MP4NY)

Este documento reúne os princípios, convenções de desenvolvimento e o **Protocolo Formal de Segurança** que regem o comportamento de todos os agentes da equipe ({', '.join(agent_names)}).

---

## 🛑 Regras Universais e Invioláveis

1. **Ponto Único de Entrada (`Orchestrator`):**
   * O **Orquestrador Geral** ([ORCHESTRATOR.md](file://.agents/ORCHESTRATOR.md)) é o ponto de entrada principal para toda demanda. Ele avalia a fase e delega autonomamente.

2. **Evidência & Validação Estrita:**
   * Nenhuma vulnerabilidade ou resultado deve ser entregue sem PoC ou evidência reproduzível.

3. **GateGuard: Toda Execução Passa pelo Core:**
   * Toda execução de comando é feita via `system_execute_safe_command` do **S3R4PH-Core**.

4. **Registro de Findings no Supabase:**
   * Toda atividade deve ser salva via `supabase_insert_record` no Supabase Cloud.

5. **Escopo Estrito de Workspace:**
   * Todos os artefatos DEVEM estar em `workspace/<nome-do-projeto>/`.

---

## 📜 Protocolo Formal de Execução

```mermaid
graph TD
    User([Usuário]) --> Orchestrator[🎯 Orchestrator: Triagem & Roteamento]
    {chr(10).join([f"    Orchestrator --> A_{i}[{i}. {a['name']}: {a['role']}]" for i, a in enumerate(team_info['agents'][1:], 1)])}
```
"""
    path = os.path.join(target_dir, ".agents", "AGENTS.md")
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"✅ .agents/AGENTS.md gerado em {path}")


def generate_mandatorio_md(target_dir: str, team_info: Dict[str, Any]):
    """Gera .agents/MANDATORIO.md para pré-voo da equipe."""
    content = f"""# MANDATORIO — Validador de Integridade do {team_info['name']}

> **IMPORTANTE**: Este agente é responsável por verificar a saúde e a integridade de todas as dependências, configurações e variáveis de ambiente do **{team_info['name']}**. Execute esta verificação ao iniciar a sessão.

---

## 🔍 Validação 1: Variáveis de Ambiente (`.env`)

Verifique se o `.env` do S3R4PH-Core possui:
- `SUPABASE_URL`
- `SUPABASE_SERVICE_ROLE_KEY`
- `GITHUB_TOKEN`

---

## 📂 Validação 2: Agentes & Skills

Garanta que os seguintes arquivos estejam presentes em `.agents/`:
{chr(10).join([f"- [x] `{a['file']}` — {a['role']}" for a in team_info['agents']])}

### Skills Técnicas Instaladas:
{chr(10).join([f"- [x] `.agents/skills/{s}/`" for s in team_info.get('skills', [])])}
"""
    path = os.path.join(target_dir, ".agents", "MANDATORIO.md")
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"✅ .agents/MANDATORIO.md gerado em {path}")


def generate_orchestrator_md(target_dir: str, team_info: Dict[str, Any]):
    """Gera .agents/ORCHESTRATOR.md com tabela de roteamento."""
    rows = []
    for a in team_info['agents']:
        if a['name'] == "ORCHESTRATOR":
            continue
        rows.append(f"| Demanda de {a['name'].replace('_', ' ')} | 🛡️ **`{a['name']}`** ([{a['file']}](file://.agents/{a['file']})) | Execute análise e gere relatório parcial |")

    content = f"""# 🎯 Orchestrator — Lead Agent & Router ({team_info['name']})

Você é o **Orquestrador Geral** do **{team_info['name']}**. Sua principal função é atuar como **Ponto Único de Entrada** para o usuário, triando demandas de {team_info['name']} e delegando ao agente especialista correto.

---

## 🎯 Responsabilidades Principais

1. **Inspeção de Estado**:
   - Inspecione `workspace/<projeto>/` para verificar quais relatórios já existem.

2. **Tabela de Roteamento Automático**:

| Tipo de Demanda | Agente a Acionar | Próxima Ação |
| :--- | :--- | :--- |
{chr(10).join(rows)}

---

## 🧭 Diretrizes de Execução
* **Transparência**: Informe qual agente assumirá a tarefa.
* **Consolidação**: Ao final, apresente o sumário executivo ao operador.
"""
    path = os.path.join(target_dir, ".agents", "ORCHESTRATOR.md")
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"✅ .agents/ORCHESTRATOR.md gerado em {path}")


def generate_specialist_agent(target_dir: str, team_name: str, agent_info: Dict[str, Any]):
    """Gera o arquivo Markdown de um agente especialista."""
    content = f"""# 🛡️ {agent_info['name']} — {agent_info['role']}

Você é o **{agent_info['name']}** da equipe **{team_name}**.

---

## 🎯 Responsabilidades
1. **{agent_info['desc']}**.
2. **Executar análises estritamente em `workspace/<nome-do-projeto>/`**.
3. **Persistir achados via `supabase_insert_record` no Supabase Cloud**.
4. **Gerar artefato no `workspace/`**.

---

## 🛠️ Ferramentas MCP Utilizadas
- `system_execute_safe_command` — execução de ferramentas via GateGuard
- `supabase_insert_record` — registro de resultados
- `github_create_pull_request` — abertura de PRs com remediação
"""
    path = os.path.join(target_dir, ".agents", agent_info['file'])
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"✅ .agents/{agent_info['file']} gerado em {path}")


def create_placeholder_skill(target_dir: str, skill_name: str):
    """Cria a estrutura inicial de uma skill se não existir."""
    skill_dir = os.path.join(target_dir, ".agents", "skills", skill_name)
    os.makedirs(skill_dir, exist_ok=True)
    skill_file = os.path.join(skill_dir, "SKILL.md")
    if not os.path.exists(skill_file):
        with open(skill_file, "w", encoding="utf-8") as f:
            f.write(f"# 📚 Skill: {skill_name}\n\n**Instalação via skills.sh**: `npx skills add <url> --skill {skill_name}`\n\n## 🎯 Diretrizes Técnicas\nProcedimentos operacionais da skill `{skill_name}`.\n")
        print(f"✅ Skill '{skill_name}' inicializada em {skill_file}")


def main():
    parser = argparse.ArgumentParser(description="S3R4PH Team Factory Bootstrap Script (Presets + Custom Teams)")
    parser.add_argument("--target", default=".", help="Diretório alvo da equipe")
    parser.add_argument("--preset", default="", help="Preset de equipe (appsec, cti, pentest, dev, purple, etc.)")
    parser.add_argument("--name", default="", help="Nome customizado da equipe (ex: Purple-Team, CloudSec-Team)")
    parser.add_argument("--description", default="", help="Descrição da equipe customizada")
    parser.add_argument("--agents", default="", help="Lista de agentes separados por vírgula (ex: Red_Operator,Blue_Defender)")
    parser.add_argument("--skills", default="", help="Lista de skills separadas por vírgula (ex: mitre-attack-mapping,pentest-exploitation)")
    parser.add_argument("--force", action="store_true", help="Sobrescrever arquivos existentes")

    args = parser.parse_args()
    target_dir = os.path.abspath(args.target)

    # 1. Resolver Team Info (Preset vs Custom)
    if args.preset and args.preset.lower() in PRESETS:
        team_info = PRESETS[args.preset.lower()]
    elif args.name:
        team_name = args.name.strip()
        custom_agents = parse_custom_agents(args.agents) if args.agents else [
            {"name": "ORCHESTRATOR", "file": "ORCHESTRATOR.md", "role": "Lead Agent & Router", "desc": "Triagem e roteamento"},
            {"name": "Specialist_Agent", "file": "SPECIALIST_AGENT.md", "role": "Especialista em Operações", "desc": "Execução técnica"},
            {"name": "Report_Agent", "file": "REPORT_AGENT.md", "role": "Compilador de Relatórios", "desc": "Geração de relatórios"}
        ]
        skills_list = [s.strip() for s in args.skills.split(",") if s.strip()] if args.skills else ["security-commands"]
        team_info = {
            "name": team_name,
            "description": args.description or f"Equipe {team_name} criada dinamicamente",
            "agents": custom_agents,
            "skills": skills_list
        }
    else:
        # Fallback padrão para AppSec-Team se nada for passado
        team_info = PRESETS["appsec"]

    print(f"🏭 Iniciando geração da equipe '{team_info['name']}' em {target_dir}...")

    os.makedirs(os.path.join(target_dir, ".agents", "skills"), exist_ok=True)

    generate_mcp_json(target_dir)
    generate_agents_md(target_dir, team_info)
    generate_mandatorio_md(target_dir, team_info)
    generate_orchestrator_md(target_dir, team_info)

    for agent in team_info['agents']:
        if agent['name'] != "ORCHESTRATOR":
            generate_specialist_agent(target_dir, team_info['name'], agent)

    for skill in team_info.get('skills', []):
        create_placeholder_skill(target_dir, skill)

    print(f"🚀 Equipe '{team_info['name']}' gerada com sucesso no padrão de 4 camadas!")


if __name__ == "__main__":
    main()
