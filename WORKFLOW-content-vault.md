# Content Vault - Field Intelligence System

**Created:** 2025-10-29
**Status:** Fully Operational
**Purpose:** Transform field conversations into campaign intelligence

---

## What This System Does

The Content Vault is a **compounding intelligence system** that captures real customer language, objections, and insights from field conversations, then feeds them directly into campaign planning and content creation. It transforms campaigns from "template-based" to "field-tested and validated."

### Key Capabilities

✅ **Weekly Harvest Capture** - 10-15 minute guided capture every Friday
✅ **Pattern Detection** - Identifies insights appearing 3+ times across accounts
✅ **Signal Strength Scoring** - ⭐ Qualitative → ⭐⭐ Pattern → ⭐⭐⭐ Performance Validated
✅ **Automatic Campaign Integration** - Agents read vault during planning/drafting
✅ **Performance Feedback Loop** - Campaign results validate which insights work
✅ **Metadata Filtering** - Surface only relevant insights by persona/industry/channel

---

## How to Use It

### Weekly Harvest (Every Friday, 10-15 min)

```bash
/harvest
```

Answer 5 guided questions:
1. **Customer Language** - Exact phrases you heard this week
2. **Objections Overcome** - Pushback you successfully handled
3. **Patterns Observed** - Themes you saw 3+ times
4. **Frameworks Applied** - Structures that changed conversations
5. **Unexpected Wins** - Surprising results and why they happened

**Output:** Structured capture saved to `/tracking/content-vault/raw-harvests/harvest-[YYYY-MM-DD].md`

**Why It Matters:** Raw captures compound. In 6 months, you'll have 100+ harvest entries to mine for patterns.

---

### Monthly Insight Validation (End of Month, 30-45 min)

```bash
/validate-insights
```

System reviews raw harvests and:
- Identifies patterns (insights appearing 3+ times)
- Cross-references with campaign performance
- Promotes validated insights to ⭐⭐ or ⭐⭐⭐
- Tags with persona/industry/channel metadata
- Organizes into campaign-ready files

**Output:** Updated validated insights in `/tracking/content-vault/validated-insights/`

**Note:** This command is planned but not yet built. Current workaround: Manual review of raw harvests.

---

### Campaign Integration (Automatic)

When you run `/plan-coldemail` or `/plan-linkedin`:

1. **Agent reads Content Vault** - Filtered by your campaign's persona, industry, channel
2. **Surfaces field-tested insights** - Customer language, objections, patterns in campaign brief
3. **Grounds messaging in reality** - Uses exact phrases from real conversations
4. **Pre-handles objections** - Incorporates responses that already worked

**Result:** Campaigns use proven language instead of templated guesses.

---

### Performance Feedback Loop

When you run `/analyze-feedback` on campaign results:

1. **System cross-references** - Which Content Vault insights were used?
2. **Marks performance-validated** - Insights used in high-performing campaigns → ⭐⭐⭐
3. **Identifies missed opportunities** - Insights ignored that should have been used
4. **Updates signal strength** - Proven insights get priority in future campaigns

**Result:** Content Vault gets smarter with every campaign.

---

## The Workflow

```
WEEKLY CAPTURE (/harvest)
│
├── Customer language heard
├── Objections overcome
├── Patterns observed (3+ times)
├── Frameworks applied
└── Unexpected wins
     ↓
MONTHLY VALIDATION (/validate-insights)
│
├── Pattern detection (3+ mentions → ⭐⭐)
├── Metadata tagging
├── Cross-reference with campaign data
└── Organize into campaign-ready files
     ↓
CAMPAIGN PLANNING (Automatic)
│
├── /plan-coldemail reads vault
├── /plan-linkedin reads vault
├── Filters by persona/industry/channel
└── Surfaces field-tested insights in briefs
     ↓
CAMPAIGN DRAFTING (Automatic)
│
├── /draft-coldemail uses exact customer phrases
├── /draft-linkedin adapts frameworks/patterns
└── Pre-handles objections from vault
     ↓
PERFORMANCE ANALYSIS (/analyze-feedback)
│
├── Cross-reference campaign results with vault
├── Mark insights as ⭐⭐⭐ when campaigns succeed
├── Identify missed opportunities
└── Update signal strength
     ↓
COMPOUNDING INTELLIGENCE
│
└── Month 1 insights inform Month 2 campaigns
    └── Month 2 results validate Month 1 patterns
        └── Content Vault gets progressively smarter
```

---

## Signal Strength Scoring

Every validated insight gets tagged with signal strength:

### ⭐ QUALITATIVE ONLY
- Heard once OR observed once OR worked once
- Captured but not yet validated
- **Confidence:** Low for campaign use
- **Action:** Capture for future pattern detection

### ⭐⭐ PATTERN CONFIRMED
- Heard/observed/worked 3+ times across accounts
- Qualitative validation (consistency across contexts)
- **Confidence:** Medium-high for campaign use
- **Action:** Test in campaigns to validate performance

### ⭐⭐⭐ PERFORMANCE VALIDATED
- Pattern confirmed (⭐⭐) AND used in campaign AND drove above-baseline performance
- Quantitative + qualitative validation (triangulated)
- **Confidence:** Highest for campaign use
- **Action:** Prioritize in all future campaigns

---

## Directory Structure

```
/tracking/content-vault/
├── README.md (comprehensive system documentation)
├── raw-harvests/
│   ├── harvest-2025-10-25.md (weekly captures, unprocessed)
│   ├── harvest-2025-11-01.md
│   └── harvest-2025-11-08.md
├── validated-insights/ (Planned - not yet built)
│   ├── customer-language.md (exact phrases that resonate)
│   ├── objections-overcome.md (pushback + successful responses)
│   ├── patterns-observed.md (recurring themes across 3+ accounts)
│   ├── frameworks-applied.md (structures that changed conversations)
│   └── unexpected-wins.md (surprising results + root causes)
└── campaign-ready/ (Planned - not yet built)
    ├── manufacturing-insights.md (tagged for manufacturing)
    ├── hr-leader-insights.md (tagged for HR persona)
    └── calculator-insights.md (calculator positioning validation)
```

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

**Why Tagging Matters:** Campaign planning agents filter Content Vault by tags to surface only relevant insights. Without proper tagging, insights won't surface at the right time.

**Reference:** Full taxonomy at `/project-scope-c2o-phase1/inputs-context/metadata-taxonomy.md`

---

## Example: Field Conversation → Campaign

**Week 1: Harvest Capture**
```
Conversation: Manufacturing CHRO says:
"We have 50 certified translators but only 5 can run a meeting without freezing."

/harvest captures:
- Customer language: "certified but freeze in meetings"
- Pattern: CHROs admit gap between certification and functional fluency
- Signal strength: ⭐ (heard once)
```

**Week 4: Pattern Confirmation**
```
Similar phrases heard from 2 more manufacturing CHROs:
- "Our people pass tests but can't speak in real situations"
- "Certification doesn't equal confidence"

/validate-insights promotes to:
- Signal strength: ⭐⭐ (pattern confirmed across 3 accounts)
- Tags: #persona-executive-sponsor #industry-manufacturing #funnel-awareness
```

**Month 2: Campaign Planning**
```
/plan-coldemail for manufacturing campaign

Agent reads Content Vault, surfaces:
"Manufacturing CHROs consistently report gap between certification and functional fluency.
Exact phrases: 'Certified but freeze in meetings'"

Campaign brief includes this as Email 1 hook
```

**Month 2: Campaign Execution**
```
Campaign sends with that hook
Results: 15% reply rate vs 8% baseline

/analyze-feedback updates Content Vault:
- Signal strength: ⭐⭐⭐ (performance validated)
- Campaign usage: manufacturing-hradmin-20251007
- Performance impact: 15% reply rate vs 8% baseline
```

**Month 3: Compounding Effect**
```
Next manufacturing campaign automatically prioritizes ⭐⭐⭐ insight
Campaign gets 18% reply rate (baseline now higher with proven hooks)
Content Vault value compounds
```

---

## Integration with Other Workflows

### Feeds Into:
- **Cold Email Workflow** - Field-tested hooks and objection handling
- **LinkedIn Workflow** - Validated patterns and frameworks for posts
- **Research & Ideas Workflow** - Validates which topics employees actually ask about

### Informed By:
- **Feedback Analysis** - Campaign performance validates which insights work
- **Research Engine** - Competitor intelligence + field intelligence = powerful positioning

---

## Success Metrics

### Per-Session (Weekly Harvest)
- ✅ Completed consistently (10-15 min investment every Friday)
- ✅ Captures specific phrases (not paraphrases)
- ✅ Tags with source context (persona, industry, date)

### System-Level (Over Time)
- ✅ Content Vault grows (raw harvests accumulate)
- ✅ Pattern validation rate increases (more ⭐⭐ and ⭐⭐⭐ insights)
- ✅ Campaign performance improves (reply rates trending up)
- ✅ Campaign development speed increases (less brainstorming, more proven insights)

### Target After 6 Months
- 100+ raw harvest entries
- 30+ validated patterns (⭐⭐)
- 15+ performance-validated insights (⭐⭐⭐)
- 25%+ improvement in campaign reply rates vs baseline
- 50% reduction in campaign drafting time

---

## Commands Reference

| Command | Purpose | Frequency | Duration |
|---------|---------|-----------|----------|
| `/harvest` | Capture field intelligence | Weekly (Fridays) | 10-15 min |
| `/validate-insights` | Pattern detection & validation | Monthly | 30-45 min |
| `/plan-coldemail` | Campaign planning (reads vault automatically) | As needed | 15-20 min |
| `/plan-linkedin` | Campaign planning (reads vault automatically) | As needed | 15-20 min |
| `/analyze-feedback` | Performance feedback loop | After campaigns | 10-20 min |

**Note:** `/validate-insights` is planned but not yet built. Current approach: Manual review of raw harvests during campaign planning.

---

## Agents Reference

| Agent | Purpose | File |
|-------|---------|------|
| **harvest-capturer** | Interactive weekly capture | `.claude/agents/harvest-capturer.md` |
| **coldemail-campaign-planner** | Reads vault during planning | `.claude/agents/coldemail-campaign-planner.md` |
| **linkedin-campaign-planner** | Reads vault during planning | `.claude/agents/linkedin-campaign-planner.md` |
| **feedback-extractor** | Analyzes campaign performance | `.claude/agents/feedback-extractor.md` |

---

## Best Practices

**Weekly Harvest:**
- Capture immediately after meaningful conversations (don't wait until Friday)
- Use bullet points, raw thoughts (don't edit yet)
- Focus on specific phrases, not paraphrases
- Tag source context (persona, industry, date) in real-time

**Monthly Validation:**
- Look for patterns across personas/industries (cross-pollination opportunities)
- Don't promote to ⭐⭐ unless seen 3+ times (patience prevents noise)
- Tag liberally (over-tag vs under-tag—helps with filtering)

**Campaign Planning:**
- Trust the Content Vault (use field-tested insights vs brainstorming)
- Prioritize ⭐⭐⭐ insights (proven winners go first)
- Test ⭐⭐ insights in campaigns (only way to promote to ⭐⭐⭐)

**Performance Analysis:**
- Always cross-reference campaign results with Content Vault
- Mark performance-validated insights explicitly
- Document what worked AND what was ignored

---

## Related Documentation

- **Detailed System Doc:** `/tracking/content-vault/README.md` - Comprehensive technical documentation
- **Research & Ideas Workflow:** `/WORKFLOW-research-ideas.md` - Competitor intelligence system
- **Cold Email Workflow:** `/WORKFLOW-cold-email-linkedin.md` - Campaign execution system
- **Feedback Analysis:** `/WORKFLOW-feedback-analysis.md` - Performance analysis system
- **Main Instructions:** `/CLAUDE.md` - Quick reference for all workflows

---

**Status:** Fully operational for weekly harvests. Validation and campaign integration working through existing agents. Future enhancement: Automated validation and insight promotion system.
