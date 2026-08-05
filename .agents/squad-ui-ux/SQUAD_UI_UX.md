# 🎨 Squad-UI-UX — Especialistas em Interfaces & Experiência do Usuário

O **Squad-UI-UX** é o time multidisciplinar especializado em design de produtos digitais, experiência do usuário (UX), design de interfaces (UI), sistemas de design (Design Systems), acessibilidade (a11y) e interações visuais.

---

## 👥 Especialistas do Squad

* 🎯 **Orquestrador de UI/UX**: [UI_UX_ORCHESTRATOR.md](file://.agents/squad-ui-ux/UI_UX_ORCHESTRATOR.md)
* 🧠 **UX Researcher & Strategist**: [UX_RESEARCHER.md](file://.agents/squad-ui-ux/UX_RESEARCHER.md)
* 🎨 **UI & Visual Designer**: [UI_DESIGNER.md](file://.agents/squad-ui-ux/UI_DESIGNER.md)
* 📐 **Design System Specialist**: [DESIGN_SYSTEM_SPECIALIST.md](file://.agents/squad-ui-ux/DESIGN_SYSTEM_SPECIALIST.md)
* ♿ **Accessibility Specialist (a11y)**: [ACCESSIBILITY_SPECIALIST.md](file://.agents/squad-ui-ux/ACCESSIBILITY_SPECIALIST.md)
* ⚡ **Interaction & Prototyper Specialist**: [INTERACTION_PROTOTYPER.md](file://.agents/squad-ui-ux/INTERACTION_PROTOTYPER.md)

---

## 🔄 Fluxo de Trabalho do Squad UI/UX

```mermaid
graph TD
    UserReq([Demanda de UI/UX]) --> UIUXOrchestrator[🎯 UI/UX Orchestrator: Triagem & Escopo]
    UIUXOrchestrator --> UXResearcher[1. UX Researcher: Jornada, Personas & Fluxos de Tela]
    UXResearcher --> UIDesigner[2. UI Designer: Layout, Tipografia & Estética Visual]
    UIDesigner --> DS[3. Design System Specialist: Tokens & Componentes]
    DS --> A11y[4. Accessibility Specialist: WCAG, Contraste & ARIA]
    A11y --> Prototyper[5. Interaction Prototyper: Micro-interações & Animações]
    Prototyper --> Deliverable([Entrega de Especificações & Mockups UI/UX])
```

---

## 📄 Artefatos Gerados

Todas as entregas do Squad-UI-UX são documentadas em `workspace/<nome-do-projeto>/` no formato de especificações prontas para desenvolvimento:
* `UX_SPEC.md` — Arquitetura de informação, jornadas de usuário e mapa de navegação.
* `UI_SPEC.md` — Layouts visuais, estrutura de componentes, paletas HSL e hierarquia tipográfica.
* `DESIGN_SYSTEM_TOKENS.md` — Variáveis de cores, espaçamentos, sombras, bordas e guias para CSS/Tailwind.
* `ACCESSIBILITY_REPORT.md` — Checklist WCAG 2.1 AA, contraste e navegação adaptada.
* `INTERACTION_SPEC.md` — Especificações de transições, timings, easings e estados dos componentes (Hover, Active, Focus, Disabled).
