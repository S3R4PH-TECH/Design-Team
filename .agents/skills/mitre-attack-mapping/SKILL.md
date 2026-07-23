---
name: mitre-attack-mapping
description: Mapeamento padronizado de comportamentos de ameaças para Táticas, Técnicas e Sub-técnicas do MITRE ATT&CK e D3FEND.
---

# 🎯 Skill: MITRE ATT&CK & D3FEND Mapping

Esta habilidade define as regras de categorização de evidências e comportamentos de adversários dentro da taxonomia formal do MITRE ATT&CK (Enterprise Matrix) e contramedidas do MITRE D3FEND.

---

## 📐 Estrutura Formal de Mapeamento

Cada técnica identificada DEVE conter:
- **ID da Tática**: ex: `TA0002 - Execution`
- **ID da Técnica / Sub-técnica**: ex: `T1059.001 - PowerShell`
- **Comportamento Observado**: Descrição objetiva baseada no log/amostra.
- **MITRE D3FEND Contramedida**: ex: `D3-PSA - Process Segment Analysis` ou `D3-EHB - Executable Header Analysis`.

---

## 📋 Tabela Padrão de Mapeamento

```markdown
| Tática (Tactics) | ID Técnica | Nome da Técnica | Evidência / Comportamento Observado | Contramedida D3FEND |
| :--- | :--- | :--- | :--- | :--- |
| Execution (TA0002) | T1059.001 | PowerShell | Execução de script codificado via `-EncodedCommand` | Script Block Logging (D3-SBL) |
| Defense Evasion (TA0005) | T1027 | Obfuscated Files or Information | Payload XOR codificado em memória | Memory Scanning (D3-MS) |
| Persistence (TA0003) | T1053.005 | Scheduled Task | Criação de tarefa agendada via `schtasks /create` | Task Execution Analysis (D3-TEA) |
```
