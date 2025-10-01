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
**FluencyOps** - Position as enterprise infrastructure investment (like RevOps/IT Ops), not training vendor
- **Old World:** Legacy language training = shelf-ware, 10% engagement, no workplace performance impact
- **New World:** FluencyOps = performance infrastructure, 85%+ engagement, measurable ROI
- FROM: Incumbent Language Training Services → TO: FluencyOps
- FROM: Multilingual Dysfunction → TO: Functional Fluency
- Problem-centric (not product-focused) content approach
- Reference: `/foundational-context/Category Narrative/IMMERSE-CD-McB-093025.md`

## Tone Guidelines
**Primary Voice:** Confident, evidence-driven, encouraging, empathetic
- Less aggressive, more humble (Christian's feedback from 2025-09-30)
- Authoritative but not preachy or condescending
- Data-driven with business focus
- Reference: `/foundational-context/Style Guide/brand-writing-style-guide.md`

## Cold Email Generation Workflow (Phase 1: Manufacturing Focus)

**Current Phase:** Manufacturing industry cold emails targeting HR Admins / L&D Managers

### Step 1: Generate Emails
Use `/prompts/cold-email-generator.md` (single-step generator)
- **Input:** 4 context files (category narrative, brand guide, audience guide, lead magnet)
- **Output:** 5-email sequence (JSON + markdown)
- **Requirements:** Question hooks, FluencyOps positioning, 2-3 sentences, calculator CTA
- **Manufacturing angle:** Shift handoffs & safety incidents (Spanish ↔ English)

### Step 2: Automatic Tone Review
The `cold-email-tone-reviewer` agent (in `.claude/agents/`) will **auto-invoke** when:
- You've finished drafting emails and ask for review
- Christian mentions tone concerns ("too aggressive," "more humble")
- You're preparing emails for final approval/campaign launch

**What it does:**
- Identifies aggressive, accusatory, or condescending language
- Suggests humble, empathetic revisions
- Maintains confidence, evidence, and FluencyOps positioning
- Preserves all requirements (stats, hooks, CTAs)

### Step 3: Save & Version
- Original: `cold-email-[industry]-v[X]-[date].md`
- Revised: `cold-email-[industry]-v[X]-REVISED-[date].md`
- Location: `/Campaign Plans & Drafts/Cold Email Plan & Drafts/`

## File Organization

**Prompts:**
```
/prompts/
  - cold-email-generator.md (single-step generator)
  - cold-email-editor-agent.md (manual review template)
```

**Foundational Context:**
```
/foundational-context/
  - Category Narrative/IMMERSE-CD-McB-093025.md (FluencyOps positioning)
  - Style Guide/brand-writing-style-guide.md (voice/tone)
  - Audience/immerse-audienceguide.md (HR Admin persona)
  - Lead Magnet/immerse-leadmagnet.md (calculator positioning)
  - Audience/target-accounts-by-industry.md (industry angles)
```

**Campaign Outputs:**
```
/Campaign Plans & Drafts/Cold Email Plan & Drafts/
  - cold-email-manufacturing-v3-[date].json
  - cold-email-manufacturing-v3-[date].md
  - cold-email-manufacturing-v3-REVISED-[date].md
```

## Key Context Files Reference

**Category Narrative (FluencyOps positioning):**
`/foundational-context/Category Narrative/IMMERSE-CD-McB-093025.md`

**Brand Voice & Style:**
`/foundational-context/Style Guide/brand-writing-style-guide.md`

**Target Persona (HR Admin):**
`/foundational-context/Audience/immerse-audienceguide.md`

**Lead Magnet (Calculator):**
`/foundational-context/Lead Magnet/immerse-leadmagnet.md`

**Industry Personalization:**
`/foundational-context/Audience/target-accounts-by-industry.md`

**Project Scope:**
`/project-scope-c2o-phase1.md`

**Meeting Notes:**
`/meetings/meeting-outputreview1-Christian+Mcb-2025-09-29.md`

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

---

## Notes

- **LinkedIn campaigns:** Currently on pause until cold email workflow is perfected (as of 2025-09-30)
- **Phase 2 Industries:** BPOs, Oil & Energy, IT Services, Hospitality, Technology (after manufacturing proves out)
- **Future enhancement:** Account-based personalization using Weiser tool for company-specific financial data