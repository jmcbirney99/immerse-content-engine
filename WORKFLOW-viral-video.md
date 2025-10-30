# Viral Video Creation Workflow

**Created:** 2025-10-29
**Status:** Fully Operational
**Purpose:** Reverse-engineer viral YouTube videos and create production-ready blueprints

---

## What This System Does

The Viral Video Creator is a **content intelligence system** that analyzes high-performing YouTube videos, deconstructs their success formulas, and generates detailed production blueprints for new content that follows proven patterns.

### Key Capabilities

✅ **Hook Analysis** - Deconstruct viral hooks and create compelling variations
✅ **Structure Templating** - Reverse-engineer video architecture for new topics
✅ **Success Factor Extraction** - Identify what makes videos perform
✅ **Production-Ready Blueprints** - Detailed outlines with visual/editing cues
✅ **5-Phase Delivery** - From hook analysis to final production guide

---

## How to Use It

### Single Command

```bash
/create-viral-video
```

Provide:
1. **New Video Topic** - The subject for your video
2. **Benchmark Video(s)** - 1-3 successful videos to analyze (transcripts, titles, links)
3. **Performance Metrics** - Views, CTR, watch time from benchmark videos
4. **Optional Context** - Visual notes, editing style, audience feedback

**Output:** Complete 5-phase blueprint saved to `/outputs/viral-video/[topic-slug]/blueprint.md`

---

## The 5-Phase Blueprint

### Phase 1: Hook Analysis & Recreation

**What It Does:**
- Extracts exact hook from benchmark video (first 15 seconds)
- Psychological breakdown of why it works
- Creates 3 hook variations for your new topic

**Output:**
- Exact transcript of benchmark hook
- Psychological triggers identified (FOMO, curiosity gap, value promise, etc.)
- 3 adapted hooks for your video (Result-First, Problem-Agitation, Curiosity Gap)
- Rationale for each variation

---

### Phase 2: Full Structure Analysis & Templating

**What It Does:**
- Deconstructs benchmark video architecture
- Breaks down Intro, Main Content, Transitions, Outro
- Identifies pacing, loop closures, retention tactics

**Output:**
- Timestamped structure breakdown
- Content block templates
- Retention tactics mapped
- Adapted structure for your new topic

---

### Phase 3: Success Factor Extraction

**What It Does:**
- Identifies what makes benchmark perform
- Categorizes by Content, Visual/Editing, Psychological, Delivery
- Translates success factors to your new context

**Output:**
- Content hooks (specific examples, data points, stories)
- Visual/editing patterns (B-roll triggers, text overlays, pacing)
- Psychological elements (curiosity loops, value ladders)
- Delivery style (tone, energy, authenticity markers)

---

### Phase 4: Production-Ready Script/Outline

**What It Does:**
- Creates detailed outline with visual cues
- Scene-by-scene breakdowns
- Shot descriptions and editing notes
- Engagement markers (hook, loop closures, CTAs)

**Output:**
- Full script/outline with timestamps
- Visual production notes
- Editing cues (cuts, B-roll, text overlays)
- Retention checkpoints

---

### Phase 5: Production Guide

**What It Does:**
- Pre-production checklist
- Filming guidance
- Editing workflow
- Publishing strategy

**Output:**
- Shot list and equipment needs
- Location/setup requirements
- Editing timeline and tools
- Thumbnail/title recommendations
- Publishing best practices

---

## Example Use Case

**Scenario:** Create a video about Immerse's VR language training

```bash
/create-viral-video

> New Topic: "How VR Is Revolutionizing Corporate Language Training"
> Benchmark: "How I Learned Spanish in 3 Months Using VR" (1.2M views, 15% CTR)
> Metrics: 8min avg watch time, 12% engagement rate
> Notes: Heavy B-roll of VR headsets, before/after testimonials
```

**Output:**
```markdown
# Viral Video Blueprint: VR Corporate Language Training

## Phase 1: Hook Variations

### Benchmark Hook Analysis
"I tried learning Spanish for 5 years. Apps didn't work. Classes were boring.
Then I discovered VR and became conversational in 3 months."

**Why it works:**
- Opens with relatable failure (5 years of struggle)
- Creates curiosity gap (what's VR got to do with it?)
- Promises specific result (conversational in 3 months)

### Your Hook Option 1 (Result-First):
"We put 50 employees in VR headsets for 6 weeks. 88% went from frozen in
meetings to leading global projects. Here's how immersive AI changed
everything."

**Why it works:** Specific outcome (88%), concrete transformation,
introduces "immersive AI" curiosity gap

[... continues with full 5-phase blueprint]
```

---

## When to Use This Workflow

**Good For:**
- Creating YouTube content for Immerse thought leadership
- Adapting proven viral formulas to corporate learning topics
- Understanding what makes educational/business content perform
- Building video series with consistent success patterns

**Not For:**
- Quick social media clips (use for long-form only)
- Live presentations or webinars (different format)
- Product demos (unless framed as viral-style content)

---

## Integration with Other Workflows

### Feeds Into:
- **Research & Ideas** - Viral video topics become content ideas for other channels
- **LinkedIn Workflow** - Video scripts adapt to LinkedIn articles
- **Cold Email** - Video hooks inform email hooks

### Informed By:
- **Research Engine** - Competitor video analysis
- **Content Vault** - Field-tested topics that resonate

---

## Success Metrics

**Per Blueprint:**
- ✅ 3+ hook variations with psychological rationale
- ✅ Complete structure template adapted to new topic
- ✅ Visual/editing cues documented
- ✅ Production-ready outline with timestamps
- ✅ Publishing strategy included

**Video Performance (After Publishing):**
- Target: 10%+ CTR (click-through rate from impressions)
- Target: 50%+ avg watch time
- Target: 5%+ engagement rate (likes, comments, shares)

---

## Commands Reference

| Command | Purpose | Duration | Output |
|---------|---------|----------|--------|
| `/create-viral-video` | Generate complete blueprint | 30-45 min | 5-phase production guide |

---

## Agents Reference

| Agent | Purpose | File |
|-------|---------|------|
| **viral-video-creator** | Full blueprint generation | `.claude/agents/viral-video-creator.md` |

---

## Tips for Success

**Choosing Benchmark Videos:**
- Pick videos in similar niches (education, business, tech)
- Look for 100K+ views minimum
- Prioritize recent videos (YouTube algorithm changes)
- Check avg watch time (8+ min for long-form)

**Adapting Formulas:**
- Don't copy—adapt the psychological principles
- Match energy/tone to your brand
- Test multiple hook variations (A/B test thumbnails)
- Keep core structure, customize examples

**Production:**
- Follow the shot list (don't improvise structure)
- Use editing cues (B-roll, text overlays are critical)
- Test hooks with small audience before full production
- Monitor retention graph to validate structure

---

## Output Location

Blueprints saved to:
```
/outputs/viral-video/[topic-slug]/
└── blueprint.md (complete 5-phase guide)
```

**Example:**
`/outputs/viral-video/vr-corporate-language-training/blueprint.md`

---

## Related Documentation

- **Agent Documentation:** `.claude/agents/viral-video-creator.md` - Full agent specification
- **Research Workflow:** `/WORKFLOW-research-ideas.md` - Competitor video analysis
- **Main Instructions:** `/CLAUDE.md` - Quick reference

---

**Status:** Fully operational. Ready to reverse-engineer viral video success formulas and create production-ready blueprints.
