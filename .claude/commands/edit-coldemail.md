# /edit-coldemail

Edit and refine draft cold emails. Removes aggressive language (per Christian's "more humble" directive), verifies stat accuracy, ensures format compliance, scores using brand rubric.

## Usage

```
/edit-coldemail
```

The agent will prompt for the draft emails and editing preferences.

## What This Does

Launches the `edit-coldemail` agent to refine and polish email drafts.

The agent will:
1. Request draft emails (from `/draft-coldemail` or pasted)
2. Ask about specific concerns (tone, stats, format, brand alignment)
3. Read style guide and templates for validation rules
4. Perform comprehensive editing:
   - **Tone Audit:** Remove aggressive/accusatory/preachy language, add warmth & empathy
   - **Stat Accuracy:** Verify all stats against style guide
   - **Format Compliance:** 2-3 sentences, question hooks, no em-dashes, human CTAs
   - **Scoring Rubric:** Score 0-5 on clarity, evidence, utility, distinct POV, brand fit
5. Save polished emails to `/project-scope-c2o-phase1/outputs/cold-email-outputs/[campaign-name]/final-v1.md` and `.json`

## Critical Tone Requirements

Based on Christian's feedback (2025-09-30 and 2025-10-04):
- **Acknowledge struggle FIRST:** "I get it" / "I know" / "I understand"
- **Frame as shared challenges:** Not accusations or finger-pointing
- **Position as helper:** "I put together X to help you" (not salesperson)
- **Human CTAs:** "Let me know if you'd like the PDF" (NOT "Reply 'calculator'")
- **No em-dashes (—):** Replace with colons, commas, periods
- **Industry-specific context:** Manufacturing = shift handoffs/safety, etc.

## Scoring

Every email must score 4+/5 in all criteria:
1. Clarity (20%)
2. Evidence (20%)
3. Utility (20%)
4. Distinct POV (20%)
5. Brand Fit (20%)

## Final Output

Polished emails ready for Christian's approval and CRM upload.
