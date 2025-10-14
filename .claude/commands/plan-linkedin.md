# /plan-linkedin

Plan a LinkedIn campaign. Generates strategic campaign brief with editorial calendar, post type strategy, and engagement benchmarks.

## Usage

```
/plan-linkedin
```

The agent will prompt for any missing inputs (campaign theme, persona, objective, timeframe).

## What This Does

Launches the `plan-linkedin` agent to create a comprehensive campaign brief for LinkedIn content.

The agent will:
1. Ask for campaign inputs (theme, persona, objective, timeframe)
2. Read category narrative, audience guide, LinkedIn best performers, lead magnet, style guide
3. Generate strategic campaign brief with editorial calendar and post sequence strategy
4. Save brief to `/project-scope-c2o-phase1/outputs/linkedin-outputs/[campaign-name]/brief.md`

## Next Step

After reviewing the brief, use `/draft-linkedin` to write the actual post drafts.

## Context Files Used

- Category Narrative (FluencyOps positioning) - READ ONLY
- Audience Guide (personas, ICP, proof points)
- LinkedIn Best Performers (templates, hooks, engagement patterns)
- Lead Magnet (calculator positioning)
- Style Guide (FROTO language, voice/tone)
