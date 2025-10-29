# Content Vault - Intelligence System for Campaign Generation

## Purpose

The Content Vault is a structured intelligence gathering and validation system that captures field insights and feeds them directly into Immerse campaign planning and execution. It transforms campaigns from "template-based" to "field-tested and validated."

## How It Works

### Input: Weekly Harvest Capture
Christian captures field intelligence weekly using `/harvest` command:
- Customer language (exact phrases)
- Objections overcome
- Patterns observed (3+ times)
- Frameworks applied
- Unexpected wins

**Time Investment:** 10-15 minutes/week (Friday afternoons)
**Output:** `/tracking/content-vault/raw-harvests/harvest-[YYYY-MM-DD].md`

### Processing: Monthly Insight Validation
System reviews raw harvests using `/validate-insights` command:
- Identifies patterns (insights appearing 3+ times)
- Cross-references with campaign performance data
- Promotes validated insights to campaign-ready status
- Tags with persona/industry/channel metadata

**Frequency:** Monthly (end of month before next campaign planning)
**Output:** Updated `/tracking/content-vault/validated-insights/` files

### Output: Campaign Integration
Campaign planning agents (via `/plan-coldemail` and `/plan-linkedin`) automatically:
- Read validated insights filtered by persona/industry/channel
- Surface field-tested customer language in campaign briefs
- Ground messaging in real conversations, not templates
- Pre-handle known objections
- Reference validated patterns for social proof

**Result:** Campaigns use exact phrases that worked in real conversations

### Feedback Loop: Performance Validation
Campaign performance data (via `/analyze-feedback`) flows back into Content Vault:
- Insights used in high-performing campaigns → marked as ⭐⭐⭐ (performance validated)
- Insights ignored in underperforming campaigns → flagged for incorporation
- New customer language discovered → added to raw-harvests

**Result:** Content Vault compounds intelligence over time

---

## Directory Structure

```
/tracking/content-vault/
  README.md (this file)

  /raw-harvests/
    harvest-2025-10-20.md (weekly captures, unprocessed)
    harvest-2025-10-27.md
    harvest-2025-11-03.md

  /validated-insights/
    customer-language.md (exact phrases that resonate)
    objections-overcome.md (pushback + successful responses)
    patterns-observed.md (recurring themes across 3+ accounts)
    frameworks-applied.md (structures that changed conversations)
    unexpected-wins.md (surprising results + root causes)

  /campaign-ready/
    manufacturing-insights.md (validated insights tagged for manufacturing)
    hr-leader-insights.md (validated insights tagged for HR persona)
    calculator-insights.md (insights validating calculator positioning)
    [Additional campaign-specific insight compilations]
```

---

## Signal Strength Scoring

Every validated insight gets tagged with signal strength:

**⭐ QUALITATIVE ONLY**
- Heard once OR observed once OR worked once
- Captured but not yet validated
- Low confidence for campaign use

**⭐⭐ PATTERN CONFIRMED**
- Heard/observed/worked 3+ times across accounts
- Qualitative validation (consistency across contexts)
- Medium-high confidence for campaign use

**⭐⭐⭐ PERFORMANCE VALIDATED**
- Pattern confirmed (⭐⭐) AND used in campaign AND drove above-baseline performance
- Quantitative + qualitative validation (triangulated)
- Highest confidence for campaign use

**Campaign Planning Priority:**
1. Use ⭐⭐⭐ insights first (proven winners)
2. Test ⭐⭐ insights in campaigns (validate with data)
3. Capture ⭐ insights for future pattern detection

---

## Integration with Campaign Workflows

### Cold Email Campaigns

**Stage 1: Planning (`/plan-coldemail`)**
- Agent reads Content Vault filtered by persona/industry
- Surfaces validated customer language and patterns in brief
- Example: "Manufacturing CHROs say 'certified but freeze in meetings'"

**Stage 2: Drafting (`/draft-coldemail`)**
- Agent uses exact customer phrases from Content Vault as hooks
- Pre-handles objections from objections-overcome.md
- Example: Email 2 hook = validated customer language verbatim

**Stage 3: Editing (`/edit-coldemail`)**
- Agent validates whether draft uses Content Vault insights
- Flags templated copy that could be grounded in harvested intelligence
- Ensures performance-validated insights (⭐⭐⭐) are incorporated

### LinkedIn Campaigns

**Stage 1: Planning (`/plan-linkedin`)**
- Agent reads Content Vault filtered by persona/industry
- Builds editorial calendar around validated patterns/frameworks
- Example: Post 3 applies "Fake Fluency diagnostic" framework

**Stage 2: Drafting (`/draft-linkedin`)**
- Agent adapts frameworks-applied.md into post narratives
- Uses unexpected-wins.md for data-driven insights
- References patterns-observed.md for social proof

**Stage 3: Editing (`/edit-linkedin`)**
- Agent validates use of field-tested insights
- Ensures authentic voice (harvested insights = real conversations)

---

## Compounding Intelligence Effect

**Month 1:**
- Capture 15 raw insights via `/harvest`
- Validate 3 patterns (⭐⭐)
- Use in manufacturing campaign
- Campaign gets 15% reply rate (vs 8% baseline)
- 3 patterns → ⭐⭐⭐ (performance validated)

**Month 2:**
- Capture 15 new raw insights
- Validate 5 patterns (2 new + 3 recurring)
- Campaign planning prioritizes ⭐⭐⭐ insights from Month 1
- Use ⭐⭐ insights to test new angles
- Campaign gets 18% reply rate (compounding improvement)

**Month 3:**
- Capture 12 new raw insights (some patterns now familiar)
- Validate 4 patterns
- Content Vault now has 12 performance-validated insights (⭐⭐⭐)
- Campaign planning uses proven winners + tests new patterns
- Campaign gets 20% reply rate

**Result:** Each month, Content Vault gets smarter. Campaign quality compounds without increasing development time.

---

## Metadata Tagging System

Every validated insight must be tagged with:

**Required Tags:**
- `#persona-[name]` (executive-sponsor, ld-manager, operations-leader, etc.)
- `#industry-[name]` (manufacturing, bpo, oil-energy, it-services, etc.)
- `#funnel-[stage]` (awareness, consideration, decision)
- `#channel-[type]` (cold-email, linkedin, blog, etc.)

**Optional Tags:**
- `#objection-[type]` (price, existing-solution, timing, authority, etc.)
- `#metric-[type]` (roi, engagement, time-to-proficiency, etc.)
- `#use-case-[type]` (onboarding, global-teams, safety, customer-facing, etc.)

**Why Tagging Matters:**
Campaign planning agents filter Content Vault by tags to surface only relevant insights. Without proper tagging, insights won't surface at the right time.

---

## Workflow Commands

**`/harvest`** - Weekly capture (10-15 min)
- Guided prompts for the 5 harvest questions
- Saves to `/tracking/content-vault/raw-harvests/harvest-[YYYY-MM-DD].md`
- Frequency: Weekly (Friday afternoons)

**`/validate-insights`** - Monthly pattern detection (30-45 min)
- Reviews raw harvests for patterns (3+ mentions)
- Cross-references with campaign data
- Promotes validated insights and tags metadata
- Frequency: Monthly (end of month)

**`/plan-coldemail` and `/plan-linkedin`** - Campaign planning (Enhanced)
- Automatically reads Content Vault filtered by campaign parameters
- Surfaces field-tested insights in brief
- No manual Content Vault querying needed

**`/analyze-feedback`** - Performance feedback loop (Enhanced)
- Cross-references campaign results with Content Vault
- Marks insights as ⭐⭐⭐ when campaigns succeed
- Identifies missed opportunities
- Frequency: After every campaign send with performance data

---

## Success Metrics

**Per-Session Success:**
- ✅ Weekly harvest captures completed consistently (10-15 min investment)
- ✅ Validated insights tagged properly with persona/industry/channel
- ✅ Campaign briefs reference specific Content Vault insights by file/entry
- ✅ Draft copy uses exact customer language from validated-insights files

**System-Level Success (Over Time):**
- ✅ Content Vault grows (raw harvests accumulate)
- ✅ Pattern validation rate increases (more ⭐⭐ and ⭐⭐⭐ insights)
- ✅ Campaign performance improves (reply rates, CTR trending up)
- ✅ Campaign development speed increases (less time spent brainstorming, more time using proven insights)
- ✅ Performance-validated insights (⭐⭐⭐) drive higher baseline performance

**Target After 6 Months:**
- 100+ raw harvest entries
- 30+ validated patterns (⭐⭐)
- 15+ performance-validated insights (⭐⭐⭐)
- 25%+ improvement in campaign reply rates vs baseline
- 50% reduction in campaign drafting time (using proven hooks)

---

## Best Practices

**Weekly Harvest:**
- Capture immediately after meaningful conversations (don't wait until Friday)
- Bullet points, raw thoughts (don't edit yet)
- Focus on specific phrases, not paraphrases
- Tag source context (persona, industry, date) in real-time

**Monthly Validation:**
- Look for patterns across personas/industries (cross-pollination opportunities)
- Don't promote to ⭐⭐ unless seen 3+ times (patience prevents noise)
- Tag liberally (over-tag vs under-tag—helps with filtering)

**Campaign Planning:**
- Trust the Content Vault (use field-tested insights vs brainstorming new angles)
- Prioritize ⭐⭐⭐ insights (proven winners go first)
- Test ⭐⭐ insights in campaigns (only way to promote to ⭐⭐⭐)

**Performance Analysis:**
- Always cross-reference campaign results with Content Vault
- Mark performance-validated insights explicitly
- Document what worked AND what was ignored (missed opportunities are learning too)

---

## Example: Content Vault → Campaign Flow

**Week 1: Harvest Capture**
```
Christian talks to manufacturing CHRO who says:
"We have 50 certified translators but only 5 can run a meeting without freezing."

Christian runs /harvest, captures:
- Customer language: "certified but freeze in meetings"
- Pattern: CHROs admit gap between certification and functional fluency
- Signal strength: ⭐ (heard once)
```

**Week 4: Pattern Confirmation**
```
Christian hears similar phrases from 2 more manufacturing CHROs:
- "Our people pass tests but can't speak in real situations"
- "Certification doesn't equal confidence"

Christian runs /validate-insights, promotes to:
- Signal strength: ⭐⭐ (pattern confirmed across 3 accounts)
- Tags: #persona-executive-sponsor #industry-manufacturing #funnel-awareness
```

**Month 2: Campaign Planning**
```
Christian runs /plan-coldemail for manufacturing campaign

Agent reads Content Vault, surfaces:
"Manufacturing CHROs consistently report gap between certification and functional fluency. Exact phrases:
- 'Certified but freeze in meetings'
- 'Pass tests but can't speak in real situations'
- 'Certification doesn't equal confidence'"

Campaign brief includes hook: "We have certified translators but they freeze in meetings"
```

**Month 2: Campaign Execution**
```
Campaign sends with that hook in Email 1
Results: 15% reply rate vs 8% baseline

Christian runs /analyze-feedback on campaign data

Agent updates Content Vault:
- Signal strength: ⭐⭐⭐ (performance validated)
- Campaign usage: manufacturing-hradmin-20251007
- Performance impact: 15% reply rate vs 8% baseline
```

**Month 3: Compounding Effect**
```
Next manufacturing campaign automatically prioritizes ⭐⭐⭐ insight
Email 1 hook = proven winner from Month 2
Campaign gets 18% reply rate (baseline now higher because of proven hooks)
Content Vault has compounded value
```

---

## Maintenance & Hygiene

**Monthly:**
- Archive raw harvests older than 90 days (keep validated-insights files current)
- Review tag taxonomy (add new tags as needed, consolidate duplicates)
- Audit signal strength (promote ⭐⭐ → ⭐⭐⭐ when new campaign data available)

**Quarterly:**
- Generate Content Vault performance report (which insights drove best results)
- Identify gaps (personas/industries with thin validated insights)
- Prioritize harvest focus for next quarter (fill gaps)

**Annually:**
- Archive validated-insights to `/tracking/content-vault/archive-[YEAR]/`
- Start fresh validated-insights files (prevent bloat)
- Migrate top 20% performing insights to new year (proven evergreen content)
