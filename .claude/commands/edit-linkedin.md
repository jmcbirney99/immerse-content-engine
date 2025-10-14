# /edit-linkedin

Edit and refine draft LinkedIn posts. Removes aggressive language (per Christian's "more humble" directive), verifies stat accuracy, ensures LinkedIn best practice compliance, scores using brand rubric.

## Usage

```
/edit-linkedin
```

The agent will prompt for the draft posts and editing preferences.

## What This Does

Launches the `edit-linkedin` agent to refine and polish LinkedIn post drafts.

The agent will:
1. Request draft posts (from `/draft-linkedin` or pasted)
2. Ask about specific concerns (tone, stats, format, brand alignment)
3. Read style guide and LinkedIn best performers for validation rules
4. Perform comprehensive editing:
   - **Tone Audit:** Remove aggressive/accusatory/preachy language, add warmth & empathy
   - **Stat Accuracy:** Verify all stats against style guide
   - **Format Compliance:** Word counts, hooks, hashtags, CTAs, visual recommendations
   - **Scoring Rubric:** Score 0-5 on clarity, evidence, utility, distinct POV, brand fit
5. Save polished posts to `/project-scope-c2o-phase1/outputs/linkedin-outputs/[campaign-name]/final-v1.md` and `.json`

## Critical Tone Requirements

Based on Christian's feedback (2025-09-30, 2025-10-04, and 2025-10-07):
- **Personal and authentic:** First-person storytelling, genuine voice
- **Emotion + data blend:** Heart + metrics (not just data dumps)
- **Gratitude and community focus:** Acknowledge partners, learners, team
- **Mission-driven language:** Social impact, human connection
- **Confident but humble:** Evidence-driven, not preachy or condescending

## LinkedIn Best Practices Compliance

- Hook patterns from proven best performers
- Appropriate word count by post type
- 3-10 hashtags at end
- Clear CTA placement
- Visual/asset pairing
- Line breaks for readability
- Emoji usage (sparingly, for celebration not decoration)

## Scoring

Every post must score 4+/5 in all criteria:
1. Clarity (20%)
2. Evidence (20%)
3. Utility (20%)
4. Distinct POV (20%)
5. Brand Fit (20%)

## Final Output

Polished LinkedIn posts ready for Christian's approval and scheduling.
