# Immerse Content-to-Outbound Project

## Primary Objective
Transform cold outbound from generic "check us out" to content-specific campaigns referencing valuable resources. Target: 120 MQLs per quarter (doubling from 60).

## Success Metrics
- Replace 1+ generic email campaigns with content-specific campaigns
- Achieve higher CTR on content-focused emails vs current generic campaigns
- Generate measurable traffic to new gated content

## Cold Email Requirements (from Christian)
- 2-3 sentences max, no graphics/links
- 5-10 sends per domain to avoid spam flags
- Focus on "this content might help you" vs "we're awesome"

## Target Channels
- Primary: Cold email + LinkedIn
- Content must work across both channels with adaptations

## Target Personas
- HR leaders at multinationals (Mexico focus)
- L&D managers with language training budgets
- Operations leaders dealing with global team challenges

## Core Problems to Address
- Employees never build speaking fluency
- Silent team members in meetings
- Global initiatives stalling due to communication barriers
- HR defending antiquated 10% engagement programs vs Immerse's 86%

## Category Design Framework
"Fluency Enablement" - making language barriers obsolete
Old World vs New World positioning
Problem-centric (not product-focused) content approach

## Tone
- Authoritative but not preachy
- Data-driven with business focus
- "We understand your problem better than anyone"

## Content Creation Process
1. Problem-focused blog posts (800-1200 words)
2. Corresponding cold email templates (2-3 variations)
3. LinkedIn adaptations (multiple formats)

## File Organization
- Use /Content-Pillars/ folder structure
- Separate templates for emails vs LinkedIn
- Version control for iterations and testing

## Custom Commands for This Project
When I say "create pillar content for [topic]", generate:
- 1 blog post draft
- 3 cold email variations
- 2 LinkedIn post formats

When I say "analyze performance", review:
- Email open/click rates
- LinkedIn engagement metrics
- Blog traffic and conversion data

## Time Tracking Automation
IMPORTANT: When McB mentions ANY of these trigger phrases, automatically update the time tracking:

### Trigger Phrases:
- "log [X] hours" or "worked [X] hours"
- "track time for [activity]"
- "add to tracking" or "update tracking"
- "I spent [time] on [task]"
- "session complete" or "work session done"
- Any mention of billable work or deliverables completed

### Auto-Tracking Process:
1. ALWAYS ask for clarification if hours/activity unclear
2. Add entry to /tracking/project-tracking.md in this format:
   ```
   | YYYY-MM-DD | Hours | Category | Key Deliverables | Notes | Expenses | Status |
   ```
3. Generate CSV export automatically: `cd /tracking && python3 export-to-csv.py`
4. Confirm entry added and total hours updated

### Categories to Use:
- Discovery (meetings, research, planning)
- Content Creation (blogs, emails, templates)
- Framework Development (systems, processes, tools)
- Strategy (analysis, recommendations)
- Administrative (tracking, reporting, setup)

### Status Options:
- Completed (work finished)
- In Progress (ongoing work)
- Pending (planned work)

### Example Usage:
- "Log 2 hours" → I'll ask what you worked on
- "Worked 1.5 hours on content creation" → Auto-added to tracking
- "Session complete" → I'll ask for time/work details
- "Add to tracking: 3 hours strategy work" → Added automatically

## Important Context Files
- Category Narrative: /Copy of Category Narrative_ IMMERSE.md
- Meeting Notes: /Meetings/Christian<>McB :: Kick Off
- Project Scope: /Project Scope - Content-to-Outbound System Phase 1.md

## Content Templates (to be created)
- /templates/cold-email-template.md
- /templates/linkedin-post-template.md
- /templates/blog-post-template.md