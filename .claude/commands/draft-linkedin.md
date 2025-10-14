# /draft-linkedin

Draft LinkedIn posts from campaign brief. Applies narrative arc (Old World → New World), FROTO language, persona tailoring, and uses proven LinkedIn templates.

## Usage

```
/draft-linkedin
```

The agent will prompt for the campaign brief (from planning stage or custom brief).

## What This Does

Launches the `draft-linkedin` agent to write LinkedIn post drafts based on the campaign brief.

The agent will:
1. Request campaign brief (from `/plan-linkedin` or custom brief)
2. Ask which posts to draft (#1 only, #1-3, or full campaign)
3. Read category narrative, style guide, audience guide, lead magnet, LinkedIn best performers
4. Draft posts with:
   - Narrative arc (Old World → New World → Outcome → Choice)
   - FROTO language from style guide
   - Persona-specific tailoring
   - LinkedIn best practice formatting (word counts, hooks, hashtags, CTAs)
5. Save drafts to `/project-scope-c2o-phase1/outputs/linkedin-outputs/[campaign-name]/draft-v1.md` and `.json`

## Validation

Every post must pass validation before output:
- Word count matches post type (200-350 long-form, 80-130 short insights)
- Hook pattern from proven best performers
- 3-10 relevant hashtags included
- Clear CTA (calculator link or DM prompt)
- Visual/asset recommendation specified

## Next Step

After reviewing the drafts, use `/edit-linkedin` to refine tone and brand compliance.
