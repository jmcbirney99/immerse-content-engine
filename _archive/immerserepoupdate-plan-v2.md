# Repository Transformation Plan v2: Content Marketing Engine with PRD Core

## Overview

Transform this repo to systematically generate high-quality content marketing ideas, develop them into comprehensive PRDs, and enable multi-channel asset creation (LinkedIn, cold email, text, video, graphics). The PRD is the foundational artifact from which all channel-specific assets are created.

## Key Transformation Principles

### What We're PRESERVING (Current Strengths)

1. **Channel-aware processing** - Prevents format conflicts between channels
2. **3-stage workflow pattern (Plan → Draft → Edit)** - Proven, reusable
3. **Compounding intelligence** - Feedback loop improves system over time
4. **Modular agent architecture** - Easy to extend without breaking existing functionality
5. **Human review gates** - Maintain strategic control

### What We're ADDING (New Capabilities)

1. **AI Research Engine** - Competitor analysis, influencer research, content mining
2. **Idea Management System** - Organize/filter/prioritize ideas with metadata
3. **PRD Generation Workflow** - Single source of truth for multi-channel asset creation

**OUT OF SCOPE (Stage 2):**
- Enhanced video workflow (pending team expertise discussion)
- Distribution automation (deferred to later stage)

---

## Updated Repository Structure

```
immerse/
├── .claude/
│   ├── agents/
│   │   ├── [EXISTING] Cold Email (4 agents) - PRESERVED
│   │   ├── [EXISTING] LinkedIn (3 agents) - PRESERVED
│   │   ├── [EXISTING] Feedback System (5 agents) - PRESERVED
│   │   ├── [EXISTING] Viral Video (1 agent) - PRESERVED
│   │   ├── [NEW] Research Engine (3 agents)
│   │   │   ├── content-researcher.md
│   │   │   ├── style-extractor.md
│   │   │   └── template-creator.md
│   │   ├── [NEW] Idea Management (2 agents)
│   │   │   ├── idea-organizer.md
│   │   │   └── idea-curator.md
│   │   └── [NEW] PRD System (1 agent)
│   │       └── prd-generator.md
│   └── commands/
│       ├── [EXISTING] 11 slash commands - PRESERVED
│       ├── [NEW] /research-content
│       ├── [NEW] /add-human-idea
│       ├── [NEW] /organize-ideas
│       ├── [NEW] /curate-ideas
│       └── [NEW] /generate-prd
│
├── research/                           # NEW - AI Research outputs
│   ├── competitor-analysis/
│   │   └── [source-name]-[date]/
│   │       ├── ideas.md
│   │       ├── style-guide.md
│   │       └── templates.md
│   ├── influencer-analysis/
│   └── industry-research/
│
├── ideas/                              # NEW - Idea management system
│   ├── raw-ideas/                     # AI + human-generated ideas
│   │   ├── research-[date].md
│   │   └── human-[date].md
│   ├── organized-ideas/               # Metadata-enriched, filterable
│   │   └── ideas-organized-[date].md
│   └── curated-ideas/                 # Meeting-approved ideas
│       └── sprint-[date]-selected.md
│
├── prds/                              # NEW - Product Requirements Docs
│   └── [content-piece-name]/
│       ├── prd.md                     # Master PRD with all context
│       └── assets/                    # Generated assets
│           ├── linkedin-post.md
│           ├── youtube-script.md
│           ├── email-sequence.md
│           ├── twitter-thread.md
│           └── graphics-prompts.md   # For tools like NanoBanana
│
├── project-scope-c2o-phase1/         # EXISTING - PRESERVED
│   ├── inputs-context/                # Canonical source files
│   ├── inputs-prompts/                # Stage-specific prompts
│   └── outputs/                       # Campaign outputs
│
├── content-marketing-framework/       # EXISTING - PRESERVED
├── tracking/                          # EXISTING - PRESERVED
└── CLAUDE.md                          # UPDATE with new workflows
```

---

## Transformation Workflows

### PHASE 1: AI Research & Content Analysis

**NEW WORKFLOW: /research-content**

**Status:** TO BE DEVELOPED COLLABORATIVELY

You've indicated there are existing files with context for structuring research. Before proceeding with this workflow design, you want to:
1. Share relevant files that show existing research patterns
2. Draft the research approach step-by-step together
3. Not have AI draft this independently

**Action Required:** Please share the files that contain context for research structure, and we'll design this workflow collaboratively.

**Expected Output Structure (Placeholder):**
```markdown
## Ideas (15-25 content ideas extracted)
- [Idea 1] | Metadata: {channel: LinkedIn, topic: ROI, timing: Q4, source_credibility: high}

## Style Guide Insights
- Hook patterns observed
- Tone characteristics

## Templates
- [Template 1: Problem-Solution Arc]
```

---

### PHASE 2: Human-AI Idea Generation & Organization

**NEW WORKFLOW: /add-human-idea**

**Step-by-step:**
1. Human invokes `/add-human-idea`
2. AI prompts for required information:
   - **Idea Title:** What's the core idea?
   - **Content Type:** (LinkedIn post, video, email sequence, multi-channel)
   - **Topic/Theme:** What is this about? (ROI, case study, thought leadership, etc.)
   - **Target Persona:** Who is this for? (HR Admin, L&D Manager, CHRO)
   - **Inspiration Source:** What sparked this idea? (Meeting, customer call, industry news, competitor)
   - **Timing Sensitivity:** Evergreen, Seasonal, Time-sensitive, Event-tied
   - **Why Now?** What makes this timely/relevant?
   - **Initial Angle:** What's unique about your take?
3. AI captures responses and saves to `/ideas/raw-ideas/human-[date].md`

**Output format:**
```markdown
# Human Idea Submission - [Date]

## Idea: [Title]

**Content Type:** LinkedIn post + Video
**Topic:** ROI Calculator
**Persona:** HR Admin, L&D Manager
**Source:** Customer call where they asked "How do I prove ROI to my CFO?"
**Timing:** Time-sensitive (Q4 budget planning)
**Unique Angle:** Show hidden costs, not just direct training costs

**Additional Context:**
- Customer mentioned they're spending $500k/year on language training
- They have no visibility into communication breakdown costs
- CFO is asking for ROI justification before Q1 renewal
```

---

**NEW WORKFLOW: /organize-ideas**

**Step-by-step:**
1. Collect ideas from multiple sources:
   - AI research outputs (`/research/*/ideas.md`)
   - Human submissions (`/ideas/raw-ideas/human-[date].md`)
   - Content Vault insights (`/tracking/content-vault/validated-insights/`)
2. AI Organizer Agent processes:
   - Consolidates all ideas into single view
   - Enriches metadata for filtering:
     - **Timing:** Evergreen, Seasonal, Time-sensitive, Event-tied
     - **Source credibility:** High (competitor with 10k+ followers), Medium, Low
     - **Competitive density:** High (saturated topic), Medium, Low (unique angle)
     - **Channel fit:** LinkedIn, YouTube, Email, Twitter, Multi-channel
     - **Topic cluster:** ROI, Case Study, How-to, Industry News, Thought Leadership
     - **Effort estimate:** Low (1-2 hours), Medium (3-5 hours), High (6+ hours)
   - Saves to `/ideas/organized-ideas/ideas-organized-[date].md`

**Output format:**
```markdown
## Organized Ideas (Filterable by Metadata)

### High-Priority Ideas (Time-sensitive + High credibility + Low competition)

1. **FluencyOps ROI Calculator Video**
   - **Channel:** YouTube + LinkedIn + Email
   - **Topic:** ROI, Hidden Costs
   - **Timing:** Time-sensitive (Q4 budget planning)
   - **Source:** Customer call (High credibility)
   - **Competition:** Low (unique FluencyOps angle)
   - **Effort:** Medium (3-4 hours)
   - **Rationale:** Ties to Q4 campaign, addresses direct customer pain

### Medium-Priority Ideas (Evergreen + Medium effort)

2. **Case Study: Manufacturing Communication Gaps**
   - **Channel:** LinkedIn + Email
   - **Topic:** Case Study
   - **Timing:** Evergreen
   - **Source:** Competitor analysis (EF Corporate)
   - **Competition:** Medium
   - **Effort:** High (6+ hours, need customer approval)
```

---

### PHASE 3: Collaborative Idea Curation

**NEW WORKFLOW: /curate-ideas**

**Step-by-step:**
1. **Pre-meeting preparation:**
   - Human reviews organized ideas
   - Filters by priority/timing/channel
   - Marks candidates for discussion
2. **Live meeting (or async decision):**
   - Team discusses ideas (or solo review)
   - Records decisions: Selected, Rejected, Parked
   - Adds context (strategic rationale, campaign tie-in)
3. **Post-meeting processing:**
   - Human provides meeting recording/notes to `/curate-ideas`
   - AI Curator Agent extracts:
     - Selected ideas with rationale
     - Rejection reasons (for learning)
     - Strategic priorities identified
   - Saves to `/ideas/curated-ideas/sprint-[date]-selected.md`

**Output format:**
```markdown
## Sprint [Date] - Selected Ideas

### Idea 1: FluencyOps ROI Calculator Video
- **Decision:** SELECTED
- **Rationale:** Ties to Q4 lead magnet campaign, low competition, high conversion potential
- **Priority:** P0 (must ship this sprint)
- **Channels:** YouTube (long-form), Shorts, LinkedIn, Email
- **Strategic context:** Part of Hidden Liabilities campaign theme

### Idea 2: Case Study Video (Fortinet)
- **Decision:** PARKED
- **Rationale:** Need legal approval first, revisit in 2 weeks

### Idea 3: Industry News Reaction Post
- **Decision:** REJECTED
- **Rationale:** Topic too saturated, doesn't differentiate our positioning
```

---

### PHASE 4: PRD Generation

**NEW WORKFLOW: /generate-prd [idea-name]**

**Step-by-step:**
1. Human selects curated idea to develop
2. AI PRD Generator reads:
   - Curated idea with context
   - Universal canonical files (style guide, audience guide, category narrative)
   - Channel-specific templates for each target platform
   - Content Vault insights (filtered by persona/industry)
3. AI generates comprehensive PRD (see template below)
4. PRD saved to: `/prds/[content-piece-name]/prd.md`
5. Human + AI create assets:
   - Human works through PRD section by section
   - Invokes relevant agents as needed (`/draft-linkedin`, `/draft-coldemail`, etc.)
   - All assets saved to `/prds/[content-name]/assets/`

---

## PRD Template Design

```markdown
# PRD: [Content Piece Name]

## Overview
- **Objective:** [What is this content meant to achieve?]
- **Target Personas:** [HR Admin, L&D Manager, CHRO]
- **Campaign Theme:** [Hidden Liabilities Q4, ROI Storytelling, etc.]
- **Content Format:** [Video, LinkedIn post, Email sequence, Multi-channel]

## Core Message
- **Hook:** [Attention-grabbing opening]
- **Key Stat/Insight:** [Data point or insight that drives the message]
- **Main Argument:** [2-3 sentences summarizing the narrative]
- **CTA:** [What do we want them to do?]

## Audience Context (from Audience Guide)
- **Persona:** [Name and role]
- **Pain Points:** [Specific challenges they face]
- **Buying Triggers:** [What makes them act?]
- **Decision-making Context:** [Budget cycles, approval chains]
- **Language They Use:** [Field-validated phrases from Content Vault]

## Positioning (from Category Narrative)
- **Category:** Fluency Intelligence Platform
- **Old World vs. New World:** [Relevant frame for this piece]
- **Unique Angle:** [What differentiates this from competitor content?]

## Channel-Specific Guidance

### [Channel 1: e.g., LinkedIn Post]
- **Format:** [200-350 words, Problem-Solving Narrative template]
- **Hook Pattern:** [Personal reflection, Question, Stat]
- **Structure:** [Opening → Body → CTA]
- **Key Points to Hit:** [Bullet list]
- **CTA:** [Specific call to action]
- **Success Metrics (High-Level):**
  - Engagement rate target: [e.g., 5-8%]
  - Impression target: [e.g., 500-1000]
  - Click-through target: [e.g., 50 clicks]

### [Channel 2: e.g., Cold Email Sequence]
- **Format:** [5-email sequence]
- **Email 1 Hook:** [Question or stat]
- **Email 2-5 Structure:** [Narrative arc]
- **Success Metrics (High-Level):**
  - Open rate target: [e.g., 40-50%]
  - Reply rate target: [e.g., 5-10%]
  - Meeting booked target: [e.g., 2-3 per 100 sends]

### [Channel 3: e.g., Video - YouTube]
- **Format:** [8-12 min long-form]
- **Hook (0-15s):** [Specific opening]
- **Structure:** [Problem → Data → Solution → Demo → CTA]
- **Visual Notes:** [Screen recordings, stat overlays, graphics needed]
- **Thumbnail Concept:** [Bold stat + visual hook]
- **Graphics Prompts:** [For NanoBanana or other AI image tools]
  - Prompt 1: "Generate thumbnail with '$12,506' in bold red text..."
  - Prompt 2: "Create stat overlay showing 7.47 hours/week..."
- **Success Metrics (High-Level):**
  - View target: [e.g., 2,500 views in first 30 days]
  - Average watch time target: [e.g., 60%+ retention]
  - CTR target: [e.g., 10-15%]

### [Channel 4: e.g., Graphics/Visual Assets]
- **Asset Types Needed:** [Infographic, social media graphics, thumbnail]
- **AI Image Prompts:** [Specific prompts for NanoBanana, Midjourney, etc.]
  - "Create an infographic showing the $12,506/employee/year cost breakdown..."
  - "Design a LinkedIn carousel with 5 slides illustrating communication gap impact..."
- **Brand Guidelines:** [Colors, fonts, style from Style Guide]

## Voice & Tone (from Style Guide)
- **Tone:** Confident, evidence-driven, empathetic (not aggressive)
- **Vocabulary:** [Business impact language, avoid jargon]
- **What to Avoid:** [Superlatives, engagement-focused language]

## Content Vault Insights (Field-tested language)
- "[Specific quote from customer/prospect]" ([Persona] - [Industry])
- "[Another validated phrase]" ([Context where it resonated])
- "[Competitive intelligence]" ([Source])

## Success Criteria (High-Level Targets by Channel)

**Note:** These are initial targets. The team will refine actual values over time based on performance data.

- **LinkedIn Post:**
  - Engagement rate: 5-8%
  - Impressions: 500-1000
  - Comments/shares: 15-25
- **Cold Email:**
  - Open rate: 40-50%
  - Reply rate: 5-10%
  - Meetings booked: 2-3 per 100 sends
- **Video (YouTube):**
  - Views (30 days): 2,500
  - Avg watch time: 60%+
  - CTR: 10-15%
- **MQL Generation:**
  - [Specific lead magnet downloads, demo requests, etc.]

## Resources & References
- **Canonical Files:**
  - Category Narrative: `[file path]`
  - Style Guide: `[file path]`
  - Audience Guide: `[file path]`
- **Templates:**
  - LinkedIn: `[file path]`
  - Cold Email: `[file path]`
- **Content Vault:**
  - Relevant insights: `[file paths]`
- **Competitor Examples:**
  - `[Links to competitor content analyzed]`

## Production Notes
- **Asset Creation Workflows:**
  - Use `/draft-linkedin` for LinkedIn variants
  - Use `/draft-coldemail` for email sequence
  - Use `/create-viral-video` for video blueprint
  - [Team members will identify additional AI assistance needs]
- **Review Gates:**
  - First draft review: [Who]
  - Brand compliance check: [Who]
  - Final approval: [Who]
```

---

## Implementation Roadmap

### Week 1-2: Foundation & Research Approach (COLLABORATIVE)

**Status:** PENDING - Waiting for user to share research context files

1. **User shares research context files**
2. **Draft research approach together:**
   - Define what we extract from competitor content
   - Define metadata taxonomy
   - Design output structure
   - Test approach with 1-2 examples
3. **Build `/research-content` agent based on agreed approach**
4. **Document in CLAUDE.md**

### Week 3-4: Idea Management System

1. Create `/add-human-idea` command (with prompt-based capture)
2. Create idea organizer agent (`/organize-ideas`)
3. Create idea curator agent (`/curate-ideas`)
4. Test with research outputs + human ideas
5. Create first curated sprint backlog

### Week 5-6: PRD Generation Workflow

1. Finalize PRD template (based on template above)
2. Create PRD generator agent (`/generate-prd`)
3. Test with 1 curated idea
4. Integrate with existing agents (LinkedIn, cold email, video)
5. Validate that PRD provides sufficient context for asset creation

### Week 7-8: System Integration & Testing

1. Connect all workflows (research → ideas → PRD → asset creation)
2. Test end-to-end with 2-3 different content types
3. Feedback loop integration (performance → canonical files)
4. Documentation finalization

---

## Success Metrics

### System Performance
- **Idea generation efficiency:** 3 competitor analyses → 50+ ideas in 30 min
- **PRD generation time:** Full PRD in 15 min
- **Asset creation time:** Track time savings per channel

### Business Impact
- **MQLs generated:** Track by content type
- **Engagement rates:** Video views, LinkedIn CTR, email reply rates
- **Content output volume:** Measure baseline vs. new system (goal: meaningful increase)

### Quality Maintenance
- **Rubric scores:** Maintain 4+/5 across all content types
- **Feedback loop participation:** 80% of campaigns analyzed
- **Human review gate adherence:** No auto-pass without approval

---

## Key Changes to CLAUDE.md

1. **Add 3 new workflow sections:**
   - AI Research & Content Analysis (TBD with user)
   - Idea Management System
   - PRD Generation Workflow
2. **Update file organization** with new directories (`/research`, `/ideas`, `/prds`)
3. **Add PRD template documentation**
4. **Add human idea submission process**
5. **Document new agent behaviors**
6. **Update success metrics**

---

## Next Steps

### Immediate Actions (After Approval)

1. **User shares research context files** for collaborative approach design
2. **Together, we design the research workflow** step-by-step
3. Create new directory structure (`/research`, `/ideas`, `/prds`)
4. Build research agent + `/research-content` command (after Step 2)
5. Test with 3 competitor URLs
6. Iterate on output format based on feedback
7. Proceed through roadmap sequentially

**Estimated transformation time:** 8 weeks to fully operational system (excluding deferred Stage 2 features)

**Quick win milestone:** Research engine + idea management functional in Week 4
