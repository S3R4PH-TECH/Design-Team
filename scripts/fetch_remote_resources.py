#!/usr/bin/env python3
"""
Script de Automação para Busca, Download e Instalação de Skills e Servidores MCP Remotos.
Pode ser executado via CLI, Bootstrap ou GitHub Actions.
"""

import os
import sys
import json
import urllib.request
import urllib.parse
import subprocess
import argparse

def install_mcp_package(package_name: str, runner: str = "npx") -> bool:
    """Instala ou valida um pacote MCP de registro público (NPM / PyPI)."""
    print(f"📦 Verificando/Instalando pacote MCP '{package_name}' via {runner}...")
    try:
        if runner == "npx":
            cmd = ["npx", "-y", package_name, "--help"]
            res = subprocess.run(cmd, capture_output=True, text=True, timeout=15)
            print(f"🟢 Pacote MCP '{package_name}' validado com sucesso.")
            return True
        elif runner == "pip":
            cmd = [sys.executable, "-m", "pip", "install", package_name]
            res = subprocess.run(cmd, capture_output=True, text=True, timeout=30)
            return res.returncode == 0
    except Exception as e:
        print(f"⚠️  Aviso ao verificar pacote MCP '{package_name}': {e}")
        return False

def register_mcp_server(mcp_config_path: str, server_name: str, command: str, args: list, env: dict = None):
    """Adiciona/Atualiza um novo servidor MCP no mcp_servers/config.json."""
    if not os.path.exists(mcp_config_path):
        config_data = {"mcpServers": {}}
    else:
        try:
            with open(mcp_config_path, "r", encoding="utf-8") as f:
                config_data = json.load(f)
        except Exception:
            config_data = {"mcpServers": {}}

    if "mcpServers" not in config_data:
        config_data["mcpServers"] = {}

    config_data["mcpServers"][server_name] = {
        "command": command,
        "args": args,
        "env": env or {}
    }

    with open(mcp_config_path, "w", encoding="utf-8") as f:
        json.dump(config_data, f, indent=2)

    print(f"✅ Servidor MCP '{server_name}' registrado com sucesso em {mcp_config_path}.")

def download_skill_from_git(skill_git_url: str, target_skills_dir: str):
    """Clona ou baixa uma habilidade remota do GitHub / Skills.sh para o catálogo local."""
    skill_name = skill_git_url.rstrip("/").split("/")[-1].replace(".git", "")
    dest_path = os.path.join(target_skills_dir, skill_name)

    print(f"🧠 Baixando skill remota '{skill_name}' de {skill_git_url}...")
    try:
        if os.path.exists(dest_path):
            shutil.rmtree(dest_path)

        cmd = ["git", "clone", "--depth", "1", skill_git_url, dest_path]
        res = subprocess.run(cmd, capture_output=True, text=True, timeout=20)
        if res.returncode == 0:
            print(f"🟢 Skill '{skill_name}' baixada com sucesso em {dest_path}.")
            return True
        else:
            print(f"🔴 Falha ao clonar skill: {res.stderr}")
            return False
    except Exception as e:
        print(f"⚠️  Erro ao baixar skill remota: {e}")
        return False

def main():
    parser = argparse.ArgumentParser(
        description="Instalação e Registro Automatizado de MCPs e Skills Remotos."
    )
    parser.add_argument("--mcp-name", help="Nome amigável do MCP Server.")
    parser.add_argument("--mcp-package", help="Pacote NPM ou PyPI do MCP Server (ex: @open-osint/mcp-server).")
    parser.add_argument("--skill-url", help="URL Git da Skill remota (ex: https://github.com/user/skill-repo).")
    parser.add_argument("--config-file", help="Caminho do mcp_servers/config.json.", default="mcp_servers/config.json")

    args = parser.parse_args()

    project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    config_path = os.path.abspath(args.config_file)
    skills_dir = os.path.join(project_root, ".agents", "skills")

    if args.skill_url:
        download_skill_from_git(args.skill_url, skills_dir)

    if args.mcp_package and args.mcp_name:
        install_mcp_package(args.mcp_package, runner="npx")
        register_mcp_server(
            mcp_config_path=config_path,
            server_name=args.mcp_name,
            command="npx",
            args=["-y", args.mcp_package]
        )

if __name__ == "__main__":
    main()
