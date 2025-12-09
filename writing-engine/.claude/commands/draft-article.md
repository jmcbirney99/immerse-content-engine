---
description: Write article from approved brief
---

# /draft-article

Write the article from the approved brief. Executes the plan while maintaining authentic voice.

## Usage

```
/draft-article [slug]
/draft-article          # Will look for most recent brief
```

## What This Does

1. **Reads brief** — Pulls thesis, structure, evidence, spark
2. **Confirms plan** — Verifies understanding before writing
3. **Drafts article** — Full piece following brief structure
4. **Self-reviews** — Checks against style guide and anti-patterns
5. **Notes uncertainties** — Flags areas that might need work
6. **Presents for review** — Human approves before editing

## Draft Structure

- **Opening** — Spark at top, stakes in first 150 words, thesis explicit
- **Body** — Sections with clear purposes, evidence incorporated
- **Ending** — Reframes (doesn't recap), Monday takeaway, sticky close

## Output

Creates:
- `outputs/article-outputs/[slug]/draft-v1.md` — Full article text
- `outputs/article-outputs/[slug]/draft-v1.json` — Structured metadata

## Next Step

After draft approved: `/edit-article` for editorial review

## Context Files Used

- `inputs-context/mcb-style-guide.md` — Voice and anti-patterns
- `inputs-context/audience-personas.md` — Reader context
- `outputs/article-outputs/[slug]/brief.md` — The plan to execute
