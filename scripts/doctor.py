#!/usr/bin/env python3
import shutil
import sys
import os

def check_command(cmd_name):
    path = shutil.which(cmd_name)
    if path:
        return f"🟢 {cmd_name} instalado em: {path}"
    else:
        return f"🔴 {cmd_name} NÃO encontrado no PATH."

def check_python_library(lib_name):
    try:
        __import__(lib_name)
        return f"🟢 Biblioteca Python '{lib_name}' está instalada."
    except ImportError:
        return f"🔴 Biblioteca Python '{lib_name}' NÃO está instalada."

def main():
    print("====================================================")
    print("🏭 Agent Workspace Factory Template - Doctor Report")
    print("====================================================\n")
    
    print("--- 🛠️  Ferramentas do Sistema ---")
    print(check_command("git"))
    print(check_command("node"))
    print(check_command("npx"))
    print(check_command("python3"))
    print()

    print("--- 🐍 Ambiente Python & MCP ---")
    print(f"Versão do Python: {sys.version.split()[0]}")
    print(check_python_library("mcp"))
    print(check_python_library("pytest"))
    print()
    
    print("--- 🏭 Fábrica de Equipes & Presets ---")
    project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    bootstrap_path = os.path.join(project_root, "scripts", "bootstrap.py")
    if os.path.exists(bootstrap_path):
        print("🟢 Script de Bootstrap (scripts/bootstrap.py): Pronto.")
    else:
        print("🔴 Script de Bootstrap: NÃO encontrado.")

    presets_dir = os.path.join(project_root, ".agents", "presets")
    if os.path.exists(presets_dir):
        presets = [f.replace(".json", "") for f in os.listdir(presets_dir) if f.endswith(".json")]
        print(f"🟢 Presets disponíveis: {', '.join(sorted(presets))}")
    else:
        print("🔴 Diretório de Presets: NÃO encontrado.")

    print("\n--- 🛡️  Segurança & GateGuard ---")
    interceptor_path = os.path.join(project_root, "gateguard", "interceptor.py")
    if os.path.exists(interceptor_path):
        print("🟢 GateGuard Interceptor: Pronto.")
    else:
        print("🔴 GateGuard Interceptor: NÃO encontrado.")

    print("\n--- 📁 Arquivos e Variáveis de Ambiente ---")
    env_path = os.path.join(project_root, ".env")
    if os.path.exists(env_path):
        print("🟢 Arquivo '.env' encontrado na raiz.")
    else:
        print("🟡 Arquivo '.env' NÃO encontrado (copie .env.example para .env se necessário).")

    print("\n====================================================")

if __name__ == "__main__":
    main()
