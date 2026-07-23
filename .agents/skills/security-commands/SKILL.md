---
name: security-commands
description: Diretrizes de execução segura para testes de segurança, validação de cabeçalhos e auditoria de escopo.
---

# 🛡️ Skill: Security Commands & Scope Rules

Esta habilidade orienta a execução segura de testes e auditorias de segurança no ambiente de trabalho.

---

## 🎯 Regras Invioláveis de Escopo

1. **Autorização de Escopo Prévia**:
   - Nenhuma ação de varredura ou auditoria HTTP pode ser direcionada a alvos sem que o domínio/IP tenha sido inserido no escopo via `add_domain_to_scope`.
2. **Verificação de Escopo**:
   - Antes de efetuar requisições de auditoria, valide o alvo executando `verify_target_in_scope(url)`.
3. **Auditoria Passiva de Cabeçalhos HTTP**:
   - Utilize a ferramenta MCP `check_http_security_headers(url)` para checar HSTS, CSP, X-Frame-Options e Referrer-Policy sem impacto ao servidor alvo.
