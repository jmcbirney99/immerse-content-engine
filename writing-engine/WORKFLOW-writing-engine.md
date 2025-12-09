# Writing Engine Workflow

A human-LLM collaborative system for long-form articles and derived content.

---

## Core Philosophy

1. **AI demands more judgment, not less** — Working with AI forces you to articulate your standards explicitly
2. **Friction is deliberate** — Human review gates force ownership of creative decisions
3. **Interview before write** — AI should understand what you're trying to say before generating
4. **Three options sweet spot** — Not 2, not 5, exactly 3 angles/versions to explore without overwhelming
5. **Editorial report, not auto-fix** — AI surfaces choices with reasoning; human accepts, rejects, or revises

---

## Stage Flow

```
/add-idea (anytime)
    │
    ▼
/ideate-article
    │ Interview → 3 angles → bear case on selected
    │ Gate: Human selects angle
    ▼
/plan-article
    │ Strategic brief creation
    │ Gate: Human approves brief
    ▼
/draft-article
    │ Write from brief
    │ Gate: Human approves draft
    ▼
/edit-article
    │ Phase 1: Editorial report (issues + fixes)
    │ Gate: Human accepts/rejects suggestions
    │ Phase 2: Final draft incorporating changes
    │ Gate: Human approves for publication
    ▼
Published
```

---

## Commands

### /add-idea
Capture ideas to backlog for future content planning.

**Input:** Idea title, optional tags and notes
**Output:** Appends to `ideas/idea-backlog.md`
**Gate:** None (instant capture)

### /ideate-article
Divergent exploration of a topic to find the strongest angle.

**Input:** Topic, audience, goal (can pull from idea-backlog.md)
**Process:**
1. AI interviews you (3-5 questions) to understand intent
2. AI generates exactly 3 competing angles
3. Human selects preferred angle
4. AI provides bear case on selected angle (what could make it fail)

**Output:** `outputs/article-outputs/[slug]/ideation.md`
**Gate:** Human selects angle and acknowledges bear case

### /plan-article
Create strategic brief that carries through all stages.

**Input:** Selected angle from ideation + bear case considerations
**Output:** `outputs/article-outputs/[slug]/brief.md`
**Gate:** Human approves brief

**Brief includes:**
- Core thesis (one sentence)
- Target audience and their current belief
- Transformation (what they'll believe/do after reading)
- Structure outline with section purposes
- Key evidence/examples to include
- Spark candidates (potential opening hooks)
- Success criteria

### /draft-article
Write the article from the approved brief.

**Input:** `brief.md`
**Output:** `outputs/article-outputs/[slug]/draft-v1.md` + `draft-v1.json`
**Gate:** Human approves draft for editing

### /edit-article
Two-phase editorial process with human control.

**Phase 1: Editorial Report**
Works through these stages in order:
1. **Spark assessment** — Is the best line at the top? Does it hook?
2. **Structural review** — Stakes clear? Thesis explicit? Ending reframes?
3. **Line-level refinement** — Hedges, correlatives, passive voice, jargon
4. **Implementation roadmap** — Prioritized list of changes

**Output:** `outputs/article-outputs/[slug]/edit-report.md`
**Gate:** Human reviews report, accepts/rejects each suggestion

**Phase 2: Final Draft**
Incorporates accepted changes only.

**Output:** `outputs/article-outputs/[slug]/final-v1.md` + `final-v1.json`
**Gate:** Human approves for publication

---

## Output Structure

```
outputs/article-outputs/[slug-YYYYMMDD]/
├── ideation.md      # 3 angles + selected + bear case
├── brief.md         # THE PLAN FILE (carries through)
├── draft-v1.md      # First complete draft
├── draft-v1.json    # Structured metadata
├── edit-report.md   # Editorial report with suggestions
├── final-v1.md      # Polished final draft
└── final-v1.json    # Final metadata + publication info
```

---

## Context Files

All stages reference these files in `inputs-context/`:

| File | Purpose |
|------|---------|
| `mcb-style-guide.md` | Voice, tone, structure, anti-patterns |
| `audience-personas.md` | Target readers and their context |
| `templates-linkedin.md` | LinkedIn post templates (for derived content) |
| `templates-x.md` | X/Twitter templates (for derived content) |
| `trusted-sources.md` | Research sources and experts to reference |

Ideas live in `ideas/idea-backlog.md`.

---

## Key Process Rules

### Interview First
Before generating angles, the AI asks 3-5 questions:
- What's the core insight you want to share?
- What prompted this? (personal experience, observation, frustration)
- Who specifically is this for?
- What do you want them to do or believe differently?
- What's the one thing you don't want to leave out?

### Three Options Only
Every divergent stage generates exactly 3 options. This is enough to explore meaningfully without overwhelming. Mix and match between options is encouraged.

### Bear Case Required
After selecting an angle, AI must articulate:
- What could make this piece fail?
- What's the strongest counterargument?
- What might readers reject or misunderstand?

This surfaces risks early so the plan can address them.

### Editorial Report Format
Each issue in the report includes:
- **Location**: Where in the draft (quote the text)
- **Issue**: What's wrong and why
- **Severity**: Critical / Important / Minor
- **Suggested fix**: Specific rewrite, not vague note
- **Reasoning**: Why this matters for the piece

Human marks each: ✓ Accept / ✗ Reject / ~ Revise

### Context Degradation Warning
Quality decreases with repeated generations in the same context window. For major rework:
- Start fresh conversation
- Re-paste the brief and relevant context
- Don't chain endless revisions

### Show Reasoning
AI explains WHY something is flagged or suggested, not just WHAT to change. This helps human make informed decisions and learn patterns.

---

## Derived Content

After publishing long-form, use templates to create:
- LinkedIn posts (see `templates-linkedin.md`)
- X threads (see `templates-x.md`)
- Newsletter excerpts

The long-form piece is the foundation; derived content distills key insights for each platform.

---

*Last updated: 2025-12-08*
