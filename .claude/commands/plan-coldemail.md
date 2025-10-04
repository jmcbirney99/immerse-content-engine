# /plan-coldemail

Plan a cold email campaign. Generates strategic campaign brief with messaging hierarchy, 5-email sequence strategy, and channel compliance checks.

## Usage

```
/plan-coldemail
```

The agent will prompt for any missing inputs (industry, persona, pain points, campaign objective).

## What This Does

Launches the `plan-coldemail` agent to create a comprehensive campaign brief for cold email outreach.

The agent will:
1. Ask for campaign inputs (industry, persona, objective, pain points)
2. Read category narrative, audience guide, templates, industry angles, lead magnet
3. Generate strategic campaign brief with messaging hierarchy and 5-email sequence strategy
4. Save brief to `/project-scope-c2o-phase1/outputs/cold-email-outputs/[campaign-name]/brief.md`

## Next Step

After reviewing the brief, use `/draft-coldemail` to write the actual email drafts.

## Context Files Used

- Category Narrative (FluencyOps positioning) - READ ONLY
- Audience Guide (personas, ICP, proof points)
- Templates (cold email format rules)
- Industry Angles (industry-specific pain points)
- Lead Magnet (calculator positioning)
- Style Guide (FROTO language, voice/tone)
