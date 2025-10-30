# LinkedIn Post Generation System - Overview

**Created:** 2025-10-10
**Status:** Fully Operational
**First Campaign:** Calculator Lead Magnet (recommended)

---

## What This System Does

The LinkedIn post generation system is a **parallel content engine** to the cold email workflow. It creates branded, on-voice LinkedIn content using the same FluencyOps positioning and proven messaging frameworks - but adapted for LinkedIn's format and best practices.

### Key Capabilities

✅ **3-Stage Workflow:** Plan → Draft → Edit (mirrors cold email process)
✅ **Proven Templates:** Uses high-performing LinkedIn post patterns from Immerse's best content
✅ **Brand Compliance:** Enforces tone (confident but humble), voice (personal & authentic), approved stats
✅ **Multiple Post Types:** Long-form (200-350 words), Short insights (80-130 words), Polls
✅ **Automated Validation:** Word counts, hashtags, CTAs, hooks, visual recommendations
✅ **JSON + Markdown Output:** Structured data + human-readable drafts

---

## How to Use It

### Quick Start (3 Commands)

```
1. /plan-linkedin
   → Provide: Theme, Persona, Objective, Timeframe
   → Get: Editorial calendar with 7-10 posts planned

2. /draft-linkedin
   → Uses brief from step 1
   → Get: Draft posts using proven templates

3. /edit-linkedin
   → Uses drafts from step 2
   → Get: Polished posts ready for Christian's approval
```

### First Campaign Recommendation

**Theme:** Calculator Lead Magnet
**Mix:** 1 long-form + 4 short insights + 2 polls = 7 posts over 2 weeks
**CTA:** Try the calculator → get your personalized PDF
**Timeframe:** 2 weeks

This campaign drives calculator downloads while building thought leadership around ROI measurement.

---

## What Makes This Different from Cold Email

### Format Differences

| Element | Cold Email | LinkedIn |
|---------|-----------|----------|
| **Length** | 2-3 sentences | 200-350 words (long), 80-130 words (short) |
| **Hook** | Question hook required | Proven patterns (celebration, reflection, milestone) |
| **Links** | NO links allowed | Links encouraged (with UTM tracking) |
| **CTA** | Reply-based only | Link or DM prompt |
| **Visuals** | None | Visual/asset required |
| **Hashtags** | None | 3-10 required at end |

### Shared Elements

✅ **FluencyOps Positioning:** Same category narrative (Old World → New World)
✅ **Approved Stats:** Same claims from style guide ($12,506/employee, 86% engagement, etc.)
✅ **Tone:** Confident, evidence-driven, encouraging, empathetic (NO aggressive language)
✅ **Calculator CTA:** Both channels drive to lead magnet
✅ **Persona Targeting:** Same HR leaders, L&D managers, Operations leaders

---

## System Architecture

### Channel-Aware Processing

The system uses **channel tagging** to prevent cross-contamination:

**Channel-Specific Files:**
- `cold-email-templates.md` - Format rules for cold email ONLY
- `linkedin-best-performers-context.md` - Format rules for LinkedIn ONLY

**Universal Files (Shared):**
- `immerse-styleguide.md` - Tone, voice, approved claims (ALL channels)
- `immerse-audienceguide.md` - Personas, ICP, buying triggers (ALL channels)
- `immerse-leadmagnet.md` - Calculator positioning (ALL channels)

**Why This Matters:**
Cold email feedback about "2-3 sentences" won't accidentally update LinkedIn templates where 200-350 words is standard. Each channel maintains its unique format requirements while sharing brand voice and messaging.

---

## LinkedIn Post Types

### Long-Form Posts (200-350 words)

**Use Cases:** Problem-solving narratives, personal stories, industry insights, product launches

**Structure:**
1. Hook (proven pattern: celebration, personal reflection, milestone)
2. Personal context or story (2-3 sentences, first-person)
3. Bullet list or key highlights (3-5 points)
4. Closing gratitude/CTA
5. Hashtags (3-10 at end)
6. Visual recommendation

**Templates Available:**
- Problem-Solving Narrative
- Personal Achievement Story
- Industry Insight Revelation
- Mentorship Magic Story

### Short Insights (80-130 words)

**Use Cases:** Quick tips, myth-busting, mini-cases, contrarian takes

**Structure:**
1. Hook (1 sentence)
2. Key insight or story (2-3 sentences)
3. Application/implication (1-2 sentences)
4. Clear CTA
5. Hashtags (3-10)
6. Visual recommendation

**Angles:**
- Myth → Fact
- Process tip
- Mini-case
- Contrarian take

### Polls

**Use Cases:** Audience engagement, problem sizing, trade-off testing

**Structure:**
- Engaging question
- 4 poll options (specific, mutually exclusive)
- 3-day duration
- Caption tying results to objective
- Link in post + pinned comment

---

## Tone & Voice Requirements

### Personal and Authentic
- First-person ("I", "we", "our") not just "IMMERSE"
- Share real stories, not just features
- Show gratitude to community, partners, learners

### Emotion + Data Blend
- Heart (personal impact) + Metrics (proof)
- NOT just data dumps OR pure storytelling
- Balance both naturally

### Mission-Driven
- Connect to social impact, human connection
- Reference "transforming lives", "building community"
- Bigger "why" beyond product features

### Confident but Humble
- Evidence-driven (cite studies, stats)
- Avoid preachy ("you should")
- Avoid accusatory ("most companies fail at")
- Encouraging tone ("imagine if", "what if we could")

---

## Validation & Quality Control

### Automated Checks (Every Post)

**Format:**
- Word count matches type
- Hook pattern from best performers
- 3-10 hashtags at end
- Clear CTA stated
- Visual/asset specified

**Content:**
- Personal, authentic storytelling
- Emotion + data blend
- Mission-driven language present
- FROTO language from category narrative

**Compliance:**
- All stats match approved claims exactly
- No aggressive/condescending/preachy tone
- Gratitude and community focus present

### Brand Rubric Scoring

Every post scored 0-5 on:
1. **Clarity** (20%) - Message clear and easy to understand?
2. **Evidence** (20%) - Claims backed by approved data/proof?
3. **Utility** (20%) - Provides value to reader?
4. **Distinct POV** (20%) - Stands out with unique perspective?
5. **Brand Fit** (20%) - Aligns with Immerse voice/tone/positioning?

**Requirement:** Must score 4+ in ALL categories

---

## File Organization

### Input Files (Read by System)

**Planning Stage:**
- Category Narrative (FluencyOps positioning)
- Audience Guide (personas, ICP)
- LinkedIn Best Performers (templates, hooks)
- Lead Magnet (calculator positioning)
- Style Guide (FROTO language, voice/tone)

**Drafting Stage:**
- Campaign brief (from planning)
- LinkedIn Best Performers (templates)
- Style Guide (approved claims)
- Lead Magnet (CTA language)

**Editing Stage:**
- Draft posts
- Style Guide (tone validation)
- LinkedIn Best Performers (best practices)

### Output Files (Created by System)

**Campaign Brief:**
`/outputs/linkedin-outputs/[campaign-name]/brief.md`

**Draft Posts:**
- `/outputs/linkedin-outputs/[campaign-name]/draft-v1.md`
- `/outputs/linkedin-outputs/[campaign-name]/draft-v1.json`

**Final Posts:**
- `/outputs/linkedin-outputs/[campaign-name]/final-v1.md`
- `/outputs/linkedin-outputs/[campaign-name]/final-v1.json`

**Campaign Naming:** `[theme]-linkedin-[YYYYMMDD]`
**Example:** `calculator-leadmagnet-linkedin-20251010`

---

## Integration with Feedback System

The `/analyze-feedback` command now supports **channel-aware processing**:

### How It Works

1. **Feedback Extraction:** System tags each insight with channel applicability
   - "Cold Email ONLY" = applies only to cold email format
   - "LinkedIn ONLY" = applies only to LinkedIn format
   - "All Channels" = applies to universal files (style guide, etc.)

2. **File Review:** System reads BOTH cold email AND LinkedIn files

3. **Update Proposals:** System only proposes updates to files matching channel tags
   - Cold email feedback → only updates `cold-email-templates.md`
   - LinkedIn feedback → only updates `linkedin-best-performers-context.md`
   - Universal feedback → updates `immerse-styleguide.md`, etc.

### Example Scenario

**Feedback:** "Personal storytelling works great on LinkedIn - got 2× engagement"

**Channel Tagging:** LinkedIn ONLY

**Updates Applied:**
- ✅ Add "personal storytelling" example to `linkedin-best-performers-context.md`
- ❌ Do NOT add to `cold-email-templates.md` (different format requirements)
- ✅ MAY add to `immerse-styleguide.md` if it's a universal tone principle

This prevents format conflicts while allowing shared learnings to compound across channels.

---

## Success Metrics

### Per-Campaign Success
- ✅ All posts score 4+/5 on brand rubric
- ✅ Word counts match post types
- ✅ All stats match approved claims
- ✅ Hashtag strategy executed (3-10 per post)
- ✅ Clear CTAs driving to calculator

### System-Level Success (Over Time)
- ✅ LinkedIn templates improve with feedback analysis
- ✅ Hook patterns refined based on engagement data
- ✅ Proven post structures documented and reusable
- ✅ Brand voice consistency across all LinkedIn content
- ✅ Calculator CTA performance tracked across posts

---

## Next Steps

**To Launch First Campaign:**

1. Run `/plan-linkedin`
2. Provide: "Calculator Lead Magnet" theme, "HR leaders" persona, "Drive calculator downloads" objective, "2 weeks, 7 posts" timeframe
3. Review brief, approve
4. Run `/draft-linkedin`, select "Full campaign"
5. Review drafts, approve
6. Run `/edit-linkedin`, select "Full edit"
7. Review final posts, send to Christian for approval
8. Schedule posts, track performance
9. After campaign completes, run `/analyze-feedback` with performance data

**Documentation:**
- Full workflow: `/CLAUDE.md` (Lines 135-258)
- Slash commands: `/.claude/commands/plan-linkedin.md`, `draft-linkedin.md`, `edit-linkedin.md`
- Agents: `/.claude/agents/linkedin-campaign-planner.md`, `linkedin-drafter.md`, `linkedin-editor.md`
- Prompts: `/inputs-prompts/LinkedIn/` (3 stage-specific prompts)

---

**System Status:** ✅ Fully Operational
**Recommended First Use:** Calculator Lead Magnet Campaign
**Support:** See `/CLAUDE.md` for complete documentation
