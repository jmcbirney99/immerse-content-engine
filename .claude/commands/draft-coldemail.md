# /draft-coldemail

Draft cold emails from campaign brief. Applies narrative arc (Old World → New World), FROTO language, persona tailoring, and validates against format rules.

## Usage

```
/draft-coldemail
```

The agent will prompt for the campaign brief (from planning stage or custom brief).

## What This Does

Launches the `draft-coldemail` agent to write email drafts based on the campaign brief.

The agent will:
1. Request campaign brief (from `/plan-coldemail` or custom brief)
2. Ask which emails to draft (#1 only, #1-3, or full sequence #1-5)
3. Read category narrative, style guide, audience guide, lead magnet, templates
4. Draft emails with:
   - Narrative arc (Old World → New World → Outcome → Choice)
   - FROTO language from style guide
   - Persona-specific tailoring
   - Format validation (2-3 sentences, question hooks, no links)
5. Save drafts to `/project-scope-c2o-phase1/outputs/cold-email-outputs/[campaign-name]/draft-v1.md` and `.json`

## Validation

Every email must pass validation before output:
- 2-3 sentences max
- First sentence is question or personal/inviting hook
- No links, HTML, images
- Plain text only
- Subject line speaks to recipient's problem
- Helpful tone, reply-based CTA

## Next Step

After reviewing the drafts, use `/edit-coldemail` to refine tone and brand compliance.
