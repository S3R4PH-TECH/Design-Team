---
name: stix21-generation
description: Especificação e modelo para geração de objetos STIX 2.1 JSON em conformidade com o padrão OASIS.
---

# 📦 Skill: STIX 2.1 JSON Generation

Esta habilidade especifica como estruturar bundles de inteligência no formato oficial **STIX 2.1 (OASIS Standard)**.

---

## 🎯 Objetos STIX Fundamentais (SDO & SRO)

### 1. Bundle STIX (Container Root)
```json
{
  "type": "bundle",
  "id": "bundle--380470ae-7096-4cf3-a690-36319808d4b3",
  "objects": []
}
```

### 2. Indicator Object (SDO)
```json
{
  "type": "indicator",
  "spec_version": "2.1",
  "id": "indicator--8e2e2d2b-17d4-4cbf-938f-98ee46b3cd3f",
  "created": "2026-07-23T15:00:00.000Z",
  "modified": "2026-07-23T15:00:00.000Z",
  "name": "Malicious C2 IP Address Indicator",
  "pattern": "[ipv4-addr:value = '198.51.100.45']",
  "pattern_type": "stix",
  "valid_from": "2026-07-23T15:00:00.000Z"
}
```

### 3. Relationship Object (SRO)
```json
{
  "type": "relationship",
  "spec_version": "2.1",
  "id": "relationship--442b5b1e-3c2f-4a0e-bc0d-7b2319203841",
  "created": "2026-07-23T15:00:00.000Z",
  "modified": "2026-07-23T15:00:00.000Z",
  "relationship_type": "indicates",
  "source_ref": "indicator--8e2e2d2b-17d4-4cbf-938f-98ee46b3cd3f",
  "target_ref": "threat-actor--b2f913d8-7967-4632-9c76-58320499e011"
}
```
