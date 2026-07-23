---
name: sigma-yara-validation
description: Padrões de validação de sintaxe, campos obrigatórios e engenharia de qualidade para Regras SIGMA (SIEM) e YARA (Malware/Memória).
---

# 🔍 Skill: SIGMA & YARA Rule Validation

Esta habilidade estabelece o padrão de qualidade e validação de regras de detecção SIGMA (YAML) e assinaturas YARA.

---

## ⚡ Regras SIGMA — Campos Obrigatórios

Toda regra SIGMA gerada no projeto DEVE ser um arquivo YAML válido e conter exatamente a seguinte estrutura:

```yaml
title: Detecção de Exemplo — Processo Suspeito
id: 00000000-0000-0000-0000-000000000000
status: experimental
description: Detecta a execução de comandos suspeitos no Windows.
author: Agent Workspace Team
date: 2026/07/23
references:
  - https://attack.mitre.org/techniques/T1059/001/
tags:
  - attack.execution
  - attack.t1059.001
logsource:
  category: process_creation
  product: windows
detection:
  selection:
    CommandLine|contains:
      - '-EncodedCommand'
      - '-enc'
  condition: selection
falsepositives:
  - Atividades legítimas de administração via PowerShell.
level: medium
```

---

## 🛡️ Regras YARA — Campos Obrigatórios

Toda regra YARA DEVE conter a seção `meta` com atribuição completa e identificadores únicos:

```yara
rule Security_Malware_Example_Pattern {
    meta:
        description = "Detecta padrão específico de malware na memória ou disco"
        author = "Agent Workspace Team"
        date = "2026-07-23"
        reference = "https://agent-workspace.local"
        severity = "High"

    strings:
        $s1 = "malicious_string_identifier" ascii wide
        $h1 = { 4D 5A 90 00 03 00 00 00 }

    condition:
        uint16(0) == 0x5D4D and all of ($s*)
}
```
