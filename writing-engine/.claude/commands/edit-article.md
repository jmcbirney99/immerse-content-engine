---
description: Editorial review with human-controlled acceptance, then final draft
---

# /edit-article

Two-phase editorial process: generates report with specific fixes, human decides what to accept, then produces final draft.

## Usage

```
/edit-article [slug]
/edit-article          # Will look for most recent draft
```

## What This Does

### Phase 1: Editorial Report
1. **Spark assessment** — Is the best line at the top?
2. **Structural review** — Stakes, thesis, flow, ending
3. **Line-level refinement** — Hedges, correlatives, passive voice, jargon
4. **Implementation roadmap** — Prioritized list (critical/important/minor)

Each issue includes: location (quoted), issue, fix, reasoning, severity.
You mark each: ✓ Accept / ✗ Reject / ~ Revise

### Phase 2: Final Draft
After your decisions:
- Incorporates accepted changes
- Preserves rejected items
- Asks for direction on revise items
- Produces polished final

## Output

Creates:
- `outputs/article-outputs/[slug]/edit-report.md` — Full editorial report
- `outputs/article-outputs/[slug]/final-v1.md` — Polished article
- `outputs/article-outputs/[slug]/final-v1.json` — Final metadata

## The Friction Is Deliberate

You control what changes. AI surfaces choices with reasoning. You decide what's right for the piece.

## Next Step

After final approved: Ready for publication. Use `/templates-linkedin.md` and `/templates-x.md` for derived content.

## Context Files Used

- `inputs-context/mcb-style-guide.md` — Standards to enforce
- `outputs/article-outputs/[slug]/brief.md` — Original intent
- `outputs/article-outputs/[slug]/draft-v1.md` — Draft to edit
