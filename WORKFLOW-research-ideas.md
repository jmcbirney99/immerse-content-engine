# Research & Idea Management Workflow

**Created:** 2025-10-29
**Status:** Phase 1-3 Complete ✅ (Research Engine + Idea Organization + PRD Generation)
**System:** Fully Operational

---

## What This System Does

The Research & Idea Management system transforms competitor and industry intelligence into a curated backlog of content ideas ready for sprint planning and execution. It's a **compounding intelligence engine** that captures ideas from multiple sources, organizes them with rich metadata, and surfaces high-priority opportunities.

### Key Capabilities

✅ **Weekly Content Monitoring** - Lightweight research (3-5 ideas per source, 15-20 min)
✅ **Multiple Input Sources** - Research, human submissions, Content Vault insights
✅ **Automated Organization** - Consolidates ideas with metadata enrichment
✅ **Smart Filtering** - Multiple views (Quick Wins, Time-Sensitive, By Persona, By Topic, etc.)
✅ **PRD Generation** - Transform ideas into execution-ready briefs (15-20 min per PRD)
✅ **Sprint Planning Ready** - Prioritized backlog with recommendations
✅ **Source Attribution** - Track which ideas came from Josh Bersin, EF Corporate, etc.
✅ **Token Efficient** - 70-80% reduction vs deep research mode

---

## The Workflow (Based on Your Idea Flow Diagram)

```
INPUT SOURCES
│
├── Weekly Research (/research-content)
│   ├── Josh Bersin, EF Corporate, Workera, Learnship, etc.
│   ├── 3-5 ideas per source
│   ├── Rotate 3-4 sources/week
│   └── URLs, dates, time sensitivity tracked
│
├── Human Ideas (/add-human-idea)
│   └── Team brainstorms, spontaneous ideas
│
└── Content Vault (/harvest)
    └── Field-tested language, what worked in practice

    ↓

IDEA BACKLOG (/organize-ideas)
│
├── Consolidates all sources
├── Enriches metadata (competitive density, effort, priority)
├── Creates multiple filtering views
└── Surfaces sprint planning recommendations

    ↓

CURATION (Your Sprint Planning)
│
├── Review Quick Wins (low effort, high impact)
├── Check Time-Sensitive ideas (publish in next 7-14 days)
├── Select P0 priorities (critical for Q4 goals)
└── Choose 2-3 ideas for execution

    ↓

PRD GENERATION (/generate-prd)
│
├── Load universal context (Category Narrative, Style Guide, Audience Guide)
├── Check Content Vault for field-tested insights
├── Generate 3-5 hook variations
├── Apply FROTO language & positioning
├── Create channel-specific guidance
└── Output: Execution-ready PRD (15-20 min)

    ↓

EXECUTION (Multi-Channel Assets)
│
├── LinkedIn: /plan-linkedin → /draft-linkedin → /edit-linkedin
├── Cold Email: /plan-coldemail → /draft-coldemail → /edit-coldemail
├── Other Channels: Use PRD guardrails + channel expert execution
└── Publish & measure
```

---

## How to Use It

### Weekly Research Sprint (60-90 min every Monday)

**Step 1: Run Content Monitoring (45-60 min)**

Monitor 3-4 sources per week on rotation:

```bash
# Week 1 rotation
/research-content
> Source: https://joshbersin.com
> Type: Influencer
> Name: Josh Bersin Company
> Period: Last 7 days
> Mode: Weekly monitoring

/research-content
> Source: https://workera.ai/blog
> Type: Influencer
> Name: Workera
> Period: Last 7 days
> Mode: Weekly monitoring

/research-content
> Source: https://corporatelearning.ef.com/blog
> Type: Competitor
> Name: EF Corporate Learning
> Period: Last 7 days
> Mode: Weekly monitoring
```

**Output:** 9-15 new ideas total (3-5 per source)

---

**Step 2: Capture Human Ideas (As Needed)**

When inspiration strikes or team generates ideas:

```bash
/add-human-idea
> Follow prompts to capture:
> - Title, description, format
> - Target personas, channels, topics
> - Timing, inspiration, unique angle
```

**Output:** Structured idea files in `/content-engine/ideas/raw-ideas/`

---

**Step 3: Run Weekly Harvest (10-15 min, Fridays recommended)**

Capture field intelligence from the week:

```bash
/harvest
> Answer 5 guided questions:
> - Customer language heard this week
> - Objections you overcame
> - Patterns observed
> - Frameworks applied
> - Unexpected wins
```

**Output:** Validated insights in `/tracking/content-vault/raw-harvests/`

---

**Step 4: Organize Ideas (20-30 min)**

After collecting ideas from research, humans, and vault:

```bash
/organize-ideas
> Automatically:
> - Scans all source directories
> - Consolidates into unified backlog
> - Enriches metadata
> - Creates filtering views
> - Provides sprint recommendations
```

**Output:** Organized backlog at `/content-engine/ideas/organized-ideas/idea-backlog-[date].md`

---

**Step 5: Sprint Planning (Your Manual Review)**

Review the organized backlog and select ideas:

1. **Check Quick Wins** - Low effort, high impact (execute first)
2. **Review Time-Sensitive** - Content that should publish in next 7-14 days
3. **Prioritize P0 Ideas** - Critical for Q4 pipeline/revenue goals
4. **Look for Campaign Opportunities** - Series of related ideas
5. **Select 2-3 ideas** for execution this sprint

---

### Source Rotation Schedule

**Recommended 4-Week Rotation:**

```
Week 1: Josh Bersin, Workera, EF Corporate
Week 2: Learnship, Learnlight, goFLUENT
Week 3: Gartner, McKinsey, HBR
Week 4: Rotate back or explore new sources
```

**Why Rotate:**
- Keeps weekly time manageable (60-90 min vs 4+ hours)
- Catches timely content across multiple sources
- Source metadata enables filtering by specific influencer

---

## System Architecture

### Directory Structure

```
/content-engine/
├── research/
│   ├── competitor-analysis/
│   │   └── [company-name]-[YYYY-MM-DD]/
│   │       └── ideas.md (3-5 ideas weekly or 15-25 deep research)
│   ├── influencer-analysis/
│   │   └── [influencer-name]-[YYYY-MM-DD]/
│   │       └── ideas.md
│   └── industry-research/
│       └── [topic]-[YYYY-MM-DD]/
│           └── ideas.md
├── ideas/
│   ├── raw-ideas/
│   │   └── [idea-name]-[YYYY-MM-DD].md (from /add-human-idea)
│   ├── organized-ideas/
│   │   └── idea-backlog-[YYYY-MM-DD].md (from /organize-ideas)
│   └── curated-ideas/ (Phase 3 - sprint selections)
└── prds/ (Phase 3 - PRD generation)
```

### Research Output Format

Each research session captures:
- **Article Title** - What was analyzed
- **Article URL** - Direct link to source
- **Publish Date** - When content was posted
- **Time Sensitivity** - Timely (trending topic) or Evergreen
- **Ideas (3-5 per source)** - Each with:
  - Original topic from source
  - Immerse adaptation angle
  - Format recommendation
  - Full metadata tags
  - Key data/stats
  - Story elements

### Idea Backlog Organization

The organized backlog provides multiple views:

1. **Quick Wins** - Low effort (1-2 hrs), high impact
2. **Time-Sensitive** - Publish in next 7-14 days
3. **P0 Priorities** - Critical for Q4 goals
4. **By Persona** - Executive Sponsor, L&D Manager, Operations Leader, etc.
5. **By Topic** - Functional Fluency, AI Integration, ROI/Hidden Costs, etc.
6. **By Channel** - LinkedIn, Cold Email, Blog, Whitepaper, etc.
7. **By Source** - Josh Bersin, Workera, EF Corporate, etc.
8. **Statistics Dashboard** - Backlog composition insights

---

## Metadata System

Every idea is tagged with:

- **Persona** - Who it targets (L&D Leader, CHRO, Operations Leader, etc.)
- **Industry** - Best fit industries (Manufacturing, Tech, Finance, etc.)
- **Funnel Stage** - Awareness, Consideration, Decision
- **Channel** - LinkedIn, Cold Email, Blog, Whitepaper, Newsletter
- **Content Type** - Stat-driven, Story-based, Framework, How-to, etc.
- **Topic** - Functional Fluency, AI/Immersive Learning, ROI, Collaboration, etc.
- **Timing** - Timeless, Q4-specific, Time-sensitive, Budget season
- **Source** - Which company/person the idea came from
- **Competition** - Competitive density (Low/Medium/High)
- **Effort** - Production time estimate (Low 1-2 hrs, Medium 3-5 hrs, High 6+ hrs)
- **Campaign Fit** - Standalone, Series, Anchor piece
- **Strategic Priority** - P0 (critical), P1 (important), P2 (nice-to-have)

**Reference:** Full taxonomy at `/project-scope-c2o-phase1/inputs-context/metadata-taxonomy.md`

---

## Success Metrics

### Per Week (Sustainable Cadence)
- 3-4 sources monitored (rotating schedule)
- 9-20 new ideas generated
- 1 weekly harvest captured
- 0-3 human ideas submitted
- 1 organized backlog updated
- 2-3 ideas selected for execution

### Per Month
- ~40-80 new ideas added to backlog
- 4 harvest sessions completed
- 8-12 ideas executed
- Backlog stays current and actionable

### Quality Indicators
- Ideas have clear Immerse angle
- Metadata 100% complete
- Source URLs and dates tracked
- Time-sensitive ideas flagged
- Quick wins easily identifiable
- Campaign opportunities surfaced

---

## Current Status (Phase 1-2)

### ✅ Complete

**Phase 0: Foundation** (Week 1)
- Metadata taxonomy created (580+ lines, canonical reference)
- Content Vault system built (`/harvest` command)
- Human idea capture built (`/add-human-idea` command)
- Directory structure created

**Phase 1: Research Engine** (Week 2-3)
- Content researcher agent built
- Template creator agent built
- `/research-content` command operational
- Weekly monitoring mode (3-5 ideas, token efficient)
- Deep research mode (15-25 ideas, comprehensive)
- Article URLs, dates, time sensitivity tracking

**Phase 2: Idea Organization** (Week 3-4)
- Idea organizer agent built
- `/organize-ideas` command operational
- Multi-source consolidation working
- Metadata enrichment functional
- Multiple filtering views created
- Sprint planning recommendations generated

### 🔄 In Progress

**Testing & Iteration:**
- Test with 50+ ideas from multiple sources
- Validate weekly monitoring cadence
- Refine sprint planning workflow

### 📅 Planned

**Phase 3: PRD Generation** (Week 5-6)
- PRD template finalization
- PRD generator agent
- `/generate-prd` command
- Integration with existing draft/edit workflows

**Phase 4: Documentation & Integration** (Week 7-8)
- End-to-end testing
- Documentation updates
- User training
- System handoff

---

## Commands Reference

| Command | Purpose | Frequency | Duration |
|---------|---------|-----------|----------|
| `/research-content` | Monitor sources for new ideas | Weekly (3-4 sources) | 15-20 min/source |
| `/add-human-idea` | Capture team-generated ideas | As needed | 5-10 min |
| `/harvest` | Capture field intelligence | Weekly (Fridays) | 10-15 min |
| `/organize-ideas` | Consolidate and organize backlog | Weekly (after research) | 20-30 min |

---

## Agents Reference

| Agent | Purpose | File |
|-------|---------|------|
| **content-researcher** | Extract ideas from competitor/influencer content | `.claude/agents/content-researcher.md` |
| **template-creator** | Extract reusable content frameworks | `.claude/agents/template-creator.md` |
| **idea-organizer** | Consolidate ideas from multiple sources | `.claude/agents/idea-organizer.md` |
| **idea-capturer** | Interactive capture of human ideas | `.claude/agents/idea-capturer.md` |
| **harvest-capturer** | Interactive capture of field intelligence | `.claude/agents/harvest-capturer.md` |

---

## Tips for Success

**Weekly Monitoring:**
- Stick to 3-4 sources per week (don't try to monitor all 12 every week)
- Focus on sources that published in last 7-14 days
- Flag time-sensitive ideas immediately
- Use rotation schedule to cover all sources monthly

**Idea Organization:**
- Run `/organize-ideas` after weekly research sessions
- Review Quick Wins first - these are fastest to execute
- Look for campaign opportunities (3-5 related ideas)
- Don't let backlog grow beyond 100 ideas without curation

**Sprint Planning:**
- Select 2-3 ideas per sprint (don't overcommit)
- Balance Quick Wins with strategic anchor pieces
- Prioritize time-sensitive content
- Consider channel mix (LinkedIn + Cold Email)

**Metadata Consistency:**
- Use canonical taxonomy for all tags
- Be consistent with source names (e.g., always "Josh Bersin Company" not "Josh Bersin" or "Bersin")
- Update strategic priority (P0/P1/P2) as business goals evolve

---

## Integration with Other Workflows

### Feeds Into:
- **Cold Email Workflow** - Ideas → PRDs → `/draft-coldemail` → `/edit-coldemail`
- **LinkedIn Workflow** - Ideas → PRDs → `/draft-linkedin` → `/edit-linkedin`
- **Content Vault** - Field insights validate which topics resonate

### Informed By:
- **Feedback Analysis** - Campaign performance informs which ideas to prioritize
- **Content Vault** - Harvest insights suggest topics employees actually ask about

---

## Related Documentation

- **Transformation Plan:** `/immerserepoupdate-plan-v2.md` - Full 8-week roadmap
- **Metadata Taxonomy:** `/project-scope-c2o-phase1/inputs-context/metadata-taxonomy.md`
- **Transformation Status:** `/tracking/transformation-status.md` - Phase completion tracking
- **Content Vault:** `/tracking/content-vault/README.md` - Harvest system documentation
- **Main Instructions:** `/CLAUDE.md` - Quick reference for all workflows

---

**Status:** Fully operational for Phases 1-2. Ready for weekly research sprints and idea organization.
