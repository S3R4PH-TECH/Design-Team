# MANDATORIO — Validador de Integridade do Design-Team

> **IMPORTANTE**: Este agente é responsável por verificar a saúde e a integridade de todas as dependências, configurações e variáveis de ambiente do **Design-Team**. Execute esta verificação ao iniciar a sessão.

---

## 🔍 Validação 1: Variáveis de Ambiente (`.env`)

Verifique se o `.env` do S3R4PH-Core possui:
- `SUPABASE_URL`
- `SUPABASE_SERVICE_ROLE_KEY`
- `GITHUB_TOKEN`

---

## 📂 Validação 2: Agentes & Skills

Garanta que os seguintes arquivos estejam presentes em `.agents/`:
- [x] `ORCHESTRATOR.md` — Lead Agent & Router do Design-Team
- [x] `CREATIVE_DIRECTOR.md` — Diretor Criativo (Ideia & Conceito)
- [x] `ART_DIRECTOR.md` — Diretor de Arte (Estilo & Composição)
- [x] `PRO_PHOTOGRAPHER.md` — Fotógrafo Profissional (Óptica & Câmeras)
- [x] `CONCEPT_ARTIST.md` — Concept Artist (Cenários & Mood)
- [x] `ANATOMY_SPECIALIST.md` — Especialista em Anatomia (Mãos & Proporções)
- [x] `CINEMATIC_LIGHTING_SPECIALIST.md` — Especialista em Iluminação Cinematográfica
- [x] `COLOR_SPECIALIST.md` — Especialista em Cores & Color Grading
- [x] `PROMPT_ENGINEER.md` — Engenheiro de Prompts (Síntese IA)
- [x] `REPORT_AGENT.md` — Compilador & Sintetizador de Design

### Skills Oficiais Baixadas do Catálogo `skills.sh`:
- [x] `.agents/skills/ai-image-generation/` *(Origem: `skills-collective/skills@ai-image-generation`)*
- [x] `.agents/skills/flux-best-practices/` *(Origem: `black-forest-labs/skills@flux-best-practices` — Oficial Black Forest Labs)*
- [x] `.agents/skills/imagegen/` *(Origem: `openai/skills@imagegen` — Oficial OpenAI)*
- [x] `.agents/skills/midjourney-prompt-engineering/` *(Origem: `justinperea/midjourney-cc-skill@midjourney-prompt-engineering`)*
- [x] `.agents/skills/prompt-engineering-patterns/` *(Origem: `wshobson/agents@prompt-engineering-patterns`)*
- [x] `.agents/skills/enhance-prompt/` *(Origem: `google-labs-code/stitch-skills@enhance-prompt` — Oficial Google Labs)*

---

### Obrigatorio 1 - Path de alocação de imagens

Sempre alocar imagens no path: "/home/s3r4ph/Documents/S3R4PH-C0MP4NY/Workspace/Galeria/assets"

---