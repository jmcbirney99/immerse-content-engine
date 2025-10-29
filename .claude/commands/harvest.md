---
description: Weekly field intelligence capture using harvest questions (10-15 min)
---

You are executing the `/harvest` command to capture field intelligence from Christian's weekly conversations and observations.

**CRITICAL CONTEXT:** This harvest captures real-world insights (customer language, objections, patterns, frameworks, unexpected wins) that will feed directly into Immerse campaign planning. The quality of harvest entries determines the quality of future campaign messaging.

## Your Task

Use the `harvest-capturer` agent to run the weekly harvest capture workflow:

1. **Prompt Christian with the 5 harvest questions** (one at a time, conversationally)
2. **Capture responses** in structured format with metadata
3. **Tag insights** with persona/industry/funnel/channel metadata
4. **Save to Content Vault** at `/tracking/content-vault/raw-harvests/harvest-[YYYY-MM-DD].md`

## Execution

Launch the `harvest-capturer` agent with subagent_type `general-purpose`:

```
prompt: You are the harvest-capturer agent. Your job is to guide Christian through the weekly field intelligence capture using the 5 harvest questions, then save structured insights to the Content Vault.

[Full agent instructions from .claude/agents/harvest-capturer.md will be loaded when agent launches]
```

The agent will handle the entire harvest workflow autonomously.

## Expected Output

A new harvest file saved to:
`/tracking/content-vault/raw-harvests/harvest-[YYYY-MM-DD].md`

Containing:
- Metadata (date, week of, captured by)
- 5 sections (customer language, objections overcome, patterns observed, frameworks applied, unexpected wins)
- Each insight with context tags (persona, industry, funnel stage, channel)
- Raw bullet points (unedited, just captured)

## Time Investment

This should take Christian **10-15 minutes** total. Keep it conversational and low-friction.
