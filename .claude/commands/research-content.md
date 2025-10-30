# Research Content Command

Launch the weekly content monitoring workflow to extract fresh ideas from competitor, influencer, and industry sources.

---

## Usage

```
/research-content
```

When you run this command, you will be guided through a lightweight research workflow that:

1. **Identifies the source** - What content are we analyzing?
2. **Sets monitoring period** - How far back to look (default: last 7-14 days)
3. **Runs content researcher** - Extracts 3-5 content ideas from recent posts
4. **Saves structured output** - Ideas saved to research directory with URLs and publish dates
5. **Reports results** - Summary of findings and file paths

**Note:** This is designed for weekly monitoring. For one-time deep research of a new source, the agent will extract 15-25 ideas instead.

---

## Workflow Steps

### Step 1: Gather Research Parameters

You'll be asked to provide:
- **Source URL(s)** - Links to blog posts, articles, or company pages to analyze
- **Source type** - Competitor / Influencer / Industry Research
- **Source name** - Company or person name (e.g., "Josh Bersin Company", "EF Corporate Learning")
- **Monitoring period** - How far back to look (e.g., "Last 7 days", "Last 14 days", or "Deep research" for one-time comprehensive analysis)
- **Research mode** - Weekly monitoring (3-5 ideas) or Deep research (15-25 ideas)

### Step 2: Content Research

The **content-researcher** agent will:
- Identify content from the specified monitoring period
- Analyze 1-3 recent pieces (weekly mode) or 3-5 pieces (deep research mode)
- Extract 3-5 ideas (weekly) or 15-25 ideas (deep research)
- Tag each idea with comprehensive metadata
- Include article URLs, publish dates, and time sensitivity flags
- Identify themes, gaps, and competitive intelligence
- Save output to `/content-engine/research/[category]/[source-name]-[date]/ideas.md`

**Expected output:** Structured ideas file with metadata tags, URLs, and publish dates

### Step 3: Results Summary

You'll receive:
- File path for generated ideas output
- Count of ideas extracted
- List of articles analyzed with URLs and dates
- Time sensitivity flags for urgent/timely ideas
- Top themes identified
- Recommended next steps

---

## Output Structure

Research outputs are saved to:

```
/content-engine/research/
├── competitor-analysis/
│   └── [company-name]-[YYYY-MM-DD]/
│       └── ideas.md
├── influencer-analysis/
│   └── [influencer-name]-[YYYY-MM-DD]/
│       └── ideas.md
└── industry-research/
    └── [topic]-[YYYY-MM-DD]/
        └── ideas.md
```

**Note:** Templates are extracted separately via `/extract-templates` command (not part of weekly monitoring).

---

## Example Usage

**Weekly monitoring of a thought leader:**
```
/research-content
> Source URL: https://joshbersin.com
> Source type: Influencer
> Source name: Josh Bersin Company
> Monitoring period: Last 7 days
> Mode: Weekly monitoring (3-5 ideas)
```

**Deep research on a new competitor:**
```
/research-content
> Source URL: https://corporatelearning.ef.com/blog
> Source type: Competitor
> Source name: EF Corporate Learning
> Monitoring period: Last 30 days
> Mode: Deep research (15-25 ideas)
```

**Weekly monitoring of industry publication:**
```
/research-content
> Source URL: https://mckinsey.com/capabilities/people-and-organizational-performance
> Source type: Industry Research
> Source name: McKinsey People & Org Performance
> Monitoring period: Last 14 days
> Mode: Weekly monitoring (3-5 ideas)
```

---

## Tips for Best Results

**Source Selection:**
- Analyze 3-5 recent pieces of content per research session
- Focus on high-quality, substantive content (avoid shallow posts)
- Look for content that addresses pain points, trends, or frameworks
- Prioritize sources with strong data/evidence

**Metadata Consistency:**
- All outputs use canonical metadata taxonomy
- Tags enable filtering and organization in downstream systems
- Ensure source name is consistent across research sessions

**Integration with Other Systems:**
- Ideas flow into idea organization system (Phase 2)
- Templates inform PRD generation (Phase 3)
- Cross-reference with Content Vault for field intelligence

---

## Success Metrics

**Per Weekly Monitoring Session:**
- 3-5 high-quality content ideas extracted
- Article URLs and publish dates included
- Time sensitivity flagged
- 100% metadata compliance
- Clear Immerse adaptation guidance
- Actionable format recommendations

**Weekly Target:**
- 3-4 sources monitored per week (rotating schedule)
- 9-20 ideas generated per week total
- Consistent metadata tagging
- Source attribution for filtering

---

## Next Steps After Research

1. **Review outputs** - Check ideas and templates for quality
2. **Organize ideas** - Run `/organize-ideas` to filter and prioritize (Phase 2)
3. **Test templates** - Adapt for Immerse and test with real content
4. **Feed into Content Vault** - Cross-reference with field intelligence
5. **Plan sprints** - Use ideas for sprint planning and PRD generation

---

## Related Commands

- `/harvest` - Capture weekly field intelligence
- `/add-human-idea` - Submit human-generated content ideas
- `/organize-ideas` - Filter and prioritize ideas (Phase 2)
- `/curate-ideas` - Sprint planning curation (Phase 2)
- `/generate-prd` - Create PRDs from curated ideas (Phase 3)

---

## Reference Files

**Agent Documentation:**
- Content Researcher: `.claude/agents/content-researcher.md`
- Template Creator: `.claude/agents/template-creator.md`

**Context Files:**
- Metadata Taxonomy: `project-scope-c2o-phase1/inputs-context/metadata-taxonomy.md`
- Transformation Status: `tracking/transformation-status.md`

---

**Ready to research!** Run `/research-content` to begin extracting ideas and templates from your chosen source.
