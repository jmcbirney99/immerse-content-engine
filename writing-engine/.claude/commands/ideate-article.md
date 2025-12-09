---
description: Explore angles for a long-form article through interview and divergent thinking
---

# /ideate-article

Explore angles for a long-form article. Starts with interview, generates 3 distinct angles, helps you select, then provides bear case.

## Usage

```
/ideate-article [topic]
/ideate-article          # Will ask for topic
```

## What This Does

1. **Interview** — Asks 3-5 questions to understand your intent
2. **Generate** — Creates exactly 3 distinct angles with hooks and structure
3. **Select** — Helps you choose or combine elements
4. **Bear case** — Surfaces what could make this piece fail

## Output

Creates `outputs/article-outputs/[slug-YYYYMMDD]/ideation.md` containing:
- Interview summary
- Three angles with titles, hooks, theses, structures
- Selected angle
- Bear case analysis

## Next Step

After ideation: `/plan-article` to create strategic brief

## Context Files Used

- `inputs-context/mcb-style-guide.md` — Voice principles
- `inputs-context/audience-personas.md` — Target readers
- `ideas/idea-backlog.md` — If starting from existing idea
