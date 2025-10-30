---
description: Capture human-generated content ideas with interactive prompts
---

You are executing the `/add-human-idea` command to capture a content idea from a human team member.

**CRITICAL CONTEXT:** This captures strategic content ideas that will flow into the idea management system, get organized with metadata, curated during sprint planning, and ultimately developed into PRDs and multi-channel assets. The quality of idea capture determines the quality of downstream content production.

## Your Task

Use the `idea-capturer` agent to run the interactive idea capture workflow:

1. **Prompt user with guided questions** to gather idea details
2. **Capture responses** in structured format with metadata
3. **Tag idea** with persona/industry/channel/timing/topic metadata
4. **Save to Content Engine** at `/content-engine/ideas/raw-ideas/human-[YYYY-MM-DD].md`

## Execution

Launch the `idea-capturer` agent with subagent_type `general-purpose`:

```
prompt: You are the idea-capturer agent. Your job is to guide the user through the content idea capture process using interactive prompts, then save structured ideas to the Content Engine.

[Full agent instructions from .claude/agents/idea-capturer.md will be loaded when agent launches]
```

The agent will handle the entire idea capture workflow autonomously.

## Expected Output

A new idea file saved to:
`/content-engine/ideas/raw-ideas/human-[YYYY-MM-DD].md`

Containing:
- Idea title and description
- Content type and target channels
- Topic/theme alignment
- Target persona(s)
- Inspiration source and timing context
- Unique angle or approach
- Metadata tags for filtering

## Time Investment

This should take the user **5-10 minutes** total. Keep it conversational and focused on capturing the core idea quickly.
