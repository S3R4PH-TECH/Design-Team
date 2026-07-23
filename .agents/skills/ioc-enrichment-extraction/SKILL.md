---
name: ioc-enrichment-extraction
description: Extração, desativação (defang) e enriquecimento de Indicadores de Comprometimento (IoCs).
---

# 🩺 Skill: IoC Extraction & Enrichment

Esta habilidade define o procedimento padronizado de sanitização e extração de Indicadores de Comprometimento (IoCs).

---

## 🛑 Regra Única de Defanging

Ao manusear relatórios técnicos, amostras ou evidências brutas, TODOS os domínios, IPs e URLs devem obrigatoriamente ser desativados (*defanged*) antes da escrita final em arquivos Markdown ou documentação pública:

- **URLs**: `http://` ➡️ `hxxp://`, `https://` ➡️ `hxxps://`
- **Endereços IP**: `192.168.1.1` ➡️ `192.168.1[.]1`
- **Domínios**: `malicious-domain.com` ➡️ `malicious-domain[.]com`

---

## ⚡ Uso do MCP Tool Local

Utilize a ferramenta MCP local `defang_iocs` para transformar blocos de texto automaticamente:

```python
# Exemplo de chamada via MCP:
defang_iocs(text="Check malicious host http://badactor.com at 10.0.0.5")
# Retorno: "Check malicious host hxxp://badactor[.]com at 10.0.0[.]5"
```
