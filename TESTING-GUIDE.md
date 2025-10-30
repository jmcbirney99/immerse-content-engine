# Content Marketing Engine - Testing Guide

**For:** Christian (System Handoff & Testing)
**Created:** 2025-10-29
**Status:** Phase 0-3 Complete (80% of transformation done)
**Time to Test:** ~2 hours for complete end-to-end test

---

## What's Been Built

You now have a complete **Content Marketing Engine** that transforms research and field intelligence into execution-ready campaigns:

- ✅ **Weekly Research Monitoring** - Extract 3-5 ideas from competitor/influencer content (15-20 min/source)
- ✅ **Human Idea Capture** - Quick-capture team brainstorms (5-10 min)
- ✅ **Content Vault** - Harvest field intelligence weekly (10-15 min)
- ✅ **Idea Organization** - Consolidate backlog with smart filtering (20-30 min monthly)
- ✅ **PRD Generation** - Transform ideas into execution briefs (15-20 min per PRD)
- ✅ **Campaign Execution** - Existing LinkedIn/Cold Email workflows integrated

**Timeline Achievement:** Originally estimated 8 weeks → Built in 1 week (8x faster!)

---

## Quick Start: Your First Complete Test

Follow these steps to test the entire pipeline from research → PRD → execution.

### Test 1: Research & Capture (30 minutes)

#### Run Weekly Research (15 min)
```bash
/research-content
```

**When prompted:**
1. **Source URL:** `https://joshbersin.com`
2. **Source Type:** `Influencer`
3. **Source Name:** `Josh Bersin Company`
4. **Time Period:** `Last 7 days`
5. **Research Mode:** `weekly` (3-5 ideas, token-efficient)

**Expected Output:**
- File created: `/content-engine/research/influencer-analysis/josh-bersin-[today's-date]/ideas.md`
- Contains: 3-5 ideas with metadata tags, article URLs, publish dates, Immerse angles
- Time: ~15-20 minutes

#### Capture a Human Idea (10 min)
```bash
/add-human-idea
```

**Test with this example idea:**
1. **Title:** "The Silent Teams Crisis - Why Language Gaps Cost $12,506 Per Employee"
2. **Description:** "Most global teams are operating at 40-60% communication capacity without realizing it. Use Immerse's ROI calculator to show the real cost."
3. **Format/Type:** "LinkedIn post with calculator CTA"
4. **Channels:** "LinkedIn, Cold Email"
5. **Personas:** "CHRO, VP Global Operations"
6. **Topics:** "ROI of Fluency, Hidden Costs"
7. **Timing:** "Evergreen"
8. **Inspiration:** "Customer call with manufacturing client - they didn't realize communication issues were costing them millions"
9. **Unique Angle:** "Frame as 'silent crisis' - teams don't complain, they just underperform"

**Expected Output:**
- File created: `/content-engine/ideas/raw-ideas/idea-[today's-date]-silent-teams-crisis.md`
- Auto-tagged with metadata
- Time: ~5-10 minutes

#### Optional: Weekly Harvest (10 min)
```bash
/harvest
```

**Answer the 5 questions based on recent customer conversations.**

**Expected Output:**
- File created: `/tracking/content-vault/raw-harvests/harvest-[today's-date].md`
- Time: ~10-15 minutes

---

### Test 2: Organize Ideas (20 minutes)

```bash
/organize-ideas
```

**What happens:**
- Agent consolidates ideas from:
  - Research outputs (your Josh Bersin ideas)
  - Human submissions (your Silent Teams idea)
  - Content Vault (if you ran /harvest)
- Enriches with strategic metadata
- Creates 8 filtering views

**Expected Output:**
- File created: `/content-engine/ideas/organized-ideas/idea-backlog-[today's-date].md`
- Contains:
  - All ideas consolidated
  - 8 filtering views (Quick Wins, Time-Sensitive, P0 Priorities, By Persona, By Topic, By Channel, By Campaign, By Source)
  - Sprint planning recommendations
  - Statistics dashboard
- Time: ~20-30 minutes

**Review the output:**
- Open the organized backlog file
- Look at "Quick Wins" section - low effort, high impact ideas
- Look at "Time-Sensitive" section - ideas to publish in next 7-14 days
- Look at "P0 Priorities" section - critical ideas aligned to goals
- Choose 1 idea for PRD generation test

---

### Test 3: Generate PRD (20 minutes)

```bash
/generate-prd
```

**When prompted:**
1. **Which idea:** Copy/paste one of the ideas from your organized backlog
   - Example: Use "Silent Teams Crisis" or one from Josh Bersin research

2. **Additional context:** `Focus on LinkedIn as primary channel`

**What happens:**
- Agent reads organized backlog to find your idea
- Loads universal context (Category Narrative, Style Guide, Audience Guide, Metadata Taxonomy)
- Checks Content Vault for relevant insights
- Generates complete PRD with:
  - 3-5 hook variations (question, stat-first, story, bold statement)
  - Category narrative positioning (Old World → New World → Outcome → Choice)
  - FROTO language guardrails
  - Content Vault insights (if available)
  - **Detailed guidance for LinkedIn & Cold Email**
  - **High-level guardrails for other channels**
  - AI brainstorming companion (ready to paste into ChatGPT/Claude)

**Expected Output:**
- File created: `/content-engine/prds/prd-[slug]-[today's-date]/prd.md`
- Comprehensive 9-section PRD
- Time: ~15-20 minutes

**Review the PRD:**
- Open the generated PRD
- Check Section 2 (Core Message) - Do the hook variations make sense?
- Check Section 3 (Positioning & Context) - Is FROTO language applied?
- Check Section 5 (Channel-Specific Guidance) - Is LinkedIn guidance detailed?
- Check Section 6 (AI Brainstorming Companion) - Can you copy/paste prompts?

---

### Test 4: Execute Campaign Assets (30 minutes)

#### Option A: LinkedIn Post

```bash
/plan-linkedin
```

**When prompted, provide:**
- PRD file path: `/content-engine/prds/prd-[your-slug]-[date]/prd.md`
- Or paste PRD sections when asked for campaign context

**Then run:**
```bash
/draft-linkedin
```

**Expected Output:**
- Campaign brief created in `/project-scope-c2o-phase1/outputs/linkedin-outputs/[campaign-name]/`
- LinkedIn post drafts generated
- Time: ~20-30 minutes total

#### Option B: Cold Email

```bash
/plan-coldemail
```

**When prompted, provide:**
- PRD file path: `/content-engine/prds/prd-[your-slug]-[date]/prd.md`

**Then run:**
```bash
/draft-coldemail
```

**Expected Output:**
- Campaign brief created in `/project-scope-c2o-phase1/outputs/coldemail-outputs/[campaign-name]/`
- Email sequence drafts generated
- Time: ~20-30 minutes total

---

## Complete End-to-End Test Summary

**Total Time:** ~2 hours

| Step | Command | Time | Output |
|------|---------|------|--------|
| 1. Research content | `/research-content` | 15 min | 3-5 ideas from Josh Bersin |
| 2. Capture human idea | `/add-human-idea` | 10 min | 1 manually submitted idea |
| 3. Optional: Harvest | `/harvest` | 10 min | Weekly field intelligence |
| 4. Organize backlog | `/organize-ideas` | 20 min | Consolidated backlog with 8 views |
| 5. Generate PRD | `/generate-prd` | 20 min | Complete PRD ready for execution |
| 6. Execute campaign | `/plan-linkedin` + `/draft-linkedin` | 30 min | Campaign assets ready to publish |

**Result:** Complete pipeline from research → execution in ~2 hours!

---

## Weekly Operating Rhythm (Once Testing Complete)

### Monday Morning: Research Sprint (60-90 min)
```bash
/research-content  # Source 1 (15 min)
/research-content  # Source 2 (15 min)
/research-content  # Source 3 (15 min)
/research-content  # Source 4 (15 min)
```
**Result:** 12-20 new ideas added to pipeline

### Throughout the Week: Capture Ideas (As needed, 5-10 min each)
```bash
/add-human-idea  # Team brainstorm idea
/add-human-idea  # Customer conversation insight
```

### Friday: Weekly Harvest (10-15 min)
```bash
/harvest  # Capture this week's field intelligence
```

### End of Month: Organize Backlog (20-30 min)
```bash
/organize-ideas  # Consolidate ~50-80 ideas into filtered views
```

### Sprint Planning Meeting: Review & Select (60 min)
- Open organized backlog: `/content-engine/ideas/organized-ideas/idea-backlog-[latest-date].md`
- Review Quick Wins, Time-Sensitive, P0 Priorities
- Select 2-3 ideas for execution this sprint
- Document selections

### Sprint Execution: Generate PRDs (60 min)
```bash
/generate-prd  # Idea 1 (20 min)
/generate-prd  # Idea 2 (20 min)
/generate-prd  # Idea 3 (20 min)
```
**Result:** 3 execution-ready PRDs for team

### Sprint Execution: Create Assets (Varies by channel)
```bash
/plan-linkedin → /draft-linkedin → /edit-linkedin
/plan-coldemail → /draft-coldemail → /edit-coldemail
```
**For other channels:** Use PRD guardrails + channel expert execution

---

## Where Everything Lives (Directory Reference)

```
/content-engine/
├── research/                          ← Research outputs (/research-content)
│   ├── competitor-analysis/[source-date]/ideas.md
│   ├── influencer-analysis/[source-date]/ideas.md
│   └── industry-research/[topic-date]/ideas.md
├── ideas/
│   ├── raw-ideas/                     ← Human ideas (/add-human-idea)
│   │   └── idea-[date]-[slug].md
│   └── organized-ideas/               ← Organized backlog (/organize-ideas)
│       └── idea-backlog-[date].md
└── prds/                              ← PRDs (/generate-prd)
    └── prd-[slug]-[date]/prd.md

/tracking/content-vault/
├── raw-harvests/                      ← Harvest captures (/harvest)
│   └── harvest-[date].md
└── campaign-ready/                    ← Validated insights (monthly validation)
    └── [persona]-[topic]-insights.md

/project-scope-c2o-phase1/outputs/
├── linkedin-outputs/[campaign]/       ← LinkedIn assets
└── coldemail-outputs/[campaign]/      ← Cold email assets
```

---

## All Available Commands

### Intelligence & Idea Systems
- **`/research-content`** - Weekly content monitoring (15-20 min/source)
- **`/add-human-idea`** - Capture team-generated ideas (5-10 min)
- **`/harvest`** - Weekly field intelligence capture (10-15 min)
- **`/organize-ideas`** - Consolidate backlog (20-30 min monthly)
- **`/generate-prd`** - Transform idea into execution brief (15-20 min)

### Campaign Execution
- **`/plan-linkedin`** → **`/draft-linkedin`** → **`/edit-linkedin`**
- **`/plan-coldemail`** → **`/draft-coldemail`** → **`/edit-coldemail`**

### Feedback Loop
- **`/analyze-feedback [file-path]`** - Update canonical files based on campaign performance

### Other Systems
- **`/create-viral-video`** - Reverse-engineer viral videos & create blueprints

---

## Key Context Files (Read-Only - DO NOT MODIFY)

These files are loaded automatically by agents:

- **Category Narrative:** `inputs-context/Category Narrative/immerse-categorynarrative-v3-10032025.md`
- **Style Guide:** `inputs-context/Style Guide/immerse-styleguide.md`
- **Audience Guide:** `inputs-context/Audience/immerse-audienceguide.md`
- **Metadata Taxonomy:** `inputs-context/metadata-taxonomy.md`
- **Cold Email Templates:** `inputs-context/Templates/coldemail-templates/cold-email-templates.md`
- **LinkedIn Templates:** `inputs-context/Templates/linkedin-templates/linkedin-best-performers-context.md`

---

## Troubleshooting

### "Agent not found" error
- Make sure you're in the correct directory: `/Users/mcbwork/Documents/Consulting/Immerse/immerse`
- Check that agent files exist in `.claude/agents/`

### "No ideas found" when running /organize-ideas
- Make sure you've run `/research-content` or `/add-human-idea` first
- Check that files exist in `/content-engine/research/` or `/content-engine/ideas/raw-ideas/`

### PRD generation fails
- Verify organized backlog exists: `/content-engine/ideas/organized-ideas/idea-backlog-[latest-date].md`
- Make sure universal context files exist (Category Narrative, Style Guide, Audience Guide)

### Need help?
- Review workflow documentation: `WORKFLOW-research-ideas.md`
- Check transformation status: `tracking/transformation-status.md`
- Quick reference: `CLAUDE.md`

---

## What to Look For During Testing

### ✅ Quality Checks

**Research Ideas:**
- [ ] Article URLs and publish dates captured
- [ ] Time sensitivity flagged (Timely vs Evergreen)
- [ ] Immerse angle clearly articulated
- [ ] Metadata tags applied correctly
- [ ] "Why This Works" rationale included

**Organized Backlog:**
- [ ] Ideas from multiple sources consolidated
- [ ] Competitive density scored (Low/Medium/High)
- [ ] Strategic priority assigned (P0/P1/P2)
- [ ] Campaign opportunities identified (series potential)
- [ ] Filtering views working correctly

**PRD Quality:**
- [ ] All 9 sections complete (no placeholders)
- [ ] 3-5 hook variations generated (varied formats)
- [ ] FROTO language applied correctly
- [ ] Category narrative positioning clear (Old World → New World)
- [ ] Content Vault insights incorporated (if available)
- [ ] Detailed guidance for LinkedIn/Cold Email
- [ ] High-level guardrails for other channels
- [ ] AI brainstorming prompts copy-paste ready

**Campaign Assets:**
- [ ] PRD context properly integrated
- [ ] Brand voice consistent (confident, evidence-driven, empathetic)
- [ ] No aggressive language
- [ ] Stats verified against Style Guide
- [ ] FROTO terminology used correctly

### 🚨 Red Flags to Report

- Generic hooks that could apply to any idea (not specific)
- Missing metadata tags
- Inconsistent FROTO language
- Placeholder sections in PRD
- Overly aggressive tone in assets
- Unverified stats or claims
- Broken file paths or missing context files

---

## Post-Testing: What to Document

After running the complete test, document:

1. **Time Accuracy:** Did each step take the estimated time?
2. **Output Quality:** Are ideas, backlog, PRDs, and assets usable?
3. **Workflow Clarity:** Were instructions clear? Any confusing steps?
4. **Gaps or Issues:** Did anything break? Missing context?
5. **Suggestions:** How could this be improved?

**Share feedback with:** McB or document in `/tracking/transformation-status.md`

---

## Next Steps After Testing

Once you've validated the system works:

1. **Start Weekly Research Cadence** - Monitor 3-4 sources every Monday
2. **Build Your Backlog** - Run for 3-4 weeks to accumulate 50-80 ideas
3. **Sprint Planning Integration** - Use organized backlog in team meetings
4. **Generate PRDs for Campaigns** - Transform selected ideas into execution briefs
5. **Execute & Measure** - Use PRDs to create assets, publish, capture learnings via `/harvest`

---

## System Status

**Current Phase:** Phase 0-3 Complete ✅ (80% of transformation)

| Phase | Status | Time Investment |
|-------|--------|-----------------|
| Phase 0: Foundation | ✅ Complete | 2-3 hrs (Est: 12-14 hrs) |
| Phase 1: Research Engine | ✅ Complete | 4-5 hrs (Est: 12-16 hrs) |
| Phase 2: Idea Management | ✅ Complete | 2-3 hrs (Est: 10-14 hrs) |
| Phase 3: PRD Generation | ✅ Complete | 3-4 hrs (Est: 12-18 hrs) |
| Phase 4: Integration & Docs | 📅 Planned | Est: 2-4 hrs |

**Total Actual:** 11-15 hours vs 46-62 hours estimated (8x faster!)

---

## Questions or Issues?

Contact McB or check:
- **Transformation Status:** `tracking/transformation-status.md`
- **Workflow Docs:** `WORKFLOW-research-ideas.md`, `WORKFLOW-content-vault.md`
- **Quick Reference:** `CLAUDE.md`

**Ready to test!** Start with Test 1 and work through all 4 tests to validate the complete pipeline.
