---
description: Create strategic brief from selected angle
---

# /plan-article

Create a strategic brief from the selected angle. The brief is THE PLAN FILE that carries through drafting and editing.

## Usage

```
/plan-article [slug]
/plan-article          # Will look for most recent ideation
```

## What This Does

1. **Reads ideation** — Pulls selected angle and bear case
2. **Confirms understanding** — Verifies alignment before building
3. **Builds brief** — Thesis, audience, transformation, structure, evidence, sparks
4. **Addresses risks** — How plan handles bear case concerns
5. **Gets approval** — Human approves before drafting

## Brief Contains

- **Core thesis** — One-sentence argument
- **Target audience** — Who, current belief, prior exposure
- **Transformation** — New belief, new capability, Monday takeaway
- **Structure outline** — Section purposes and beats
- **Evidence & examples** — Specifics to include
- **Spark candidates** — 3 potential opening hooks
- **Bear case response** — How risks are addressed
- **Success criteria** — What makes this piece work

## Output

Creates `outputs/article-outputs/[slug]/brief.md`

## Next Step

After brief approved: `/draft-article` to write the piece

## Context Files Used

- `inputs-context/mcb-style-guide.md` — Structure principles
- `inputs-context/audience-personas.md` — Target readers
- `inputs-context/trusted-sources.md` — Research references
- `outputs/article-outputs/[slug]/ideation.md` — Selected angle
