# Organize Ideas Command

Consolidate ideas from research, human submissions, and Content Vault into a unified, filterable backlog ready for sprint planning.

---

## Usage

```
/organize-ideas
```

When you run this command, the idea-organizer agent will:

1. **Scan source directories** - Research, human submissions, Content Vault
2. **Consolidate all ideas** - Create unified backlog
3. **Enrich metadata** - Add competitive density, source credibility, strategic priority
4. **Create multiple views** - Filter by timing, persona, channel, topic, effort/impact
5. **Generate statistics** - Backlog composition and insights
6. **Provide recommendations** - Prioritized ideas for sprint planning
7. **Save organized backlog** - To `/content-engine/ideas/organized-ideas/`

---

## What Gets Organized

**Source 1: Research Ideas**
- Location: `/content-engine/research/**/ideas.md`
- From: Weekly content monitoring, deep research sessions
- Includes: Competitor, influencer, industry research insights

**Source 2: Human-Submitted Ideas**
- Location: `/content-engine/ideas/raw-ideas/*.md`
- From: `/add-human-idea` command, manual submissions
- Includes: Team brainstorms, client feedback insights, spontaneous ideas

**Source 3: Content Vault Insights**
- Location: `/tracking/content-vault/campaign-ready/*.md`
- From: `/harvest` command, validated field intelligence
- Includes: Customer language, objections overcome, what worked in practice

---

## Output Structure

The organized backlog includes multiple views:

### 1. Quick Wins (Low Effort, High Impact)
Ideas that can be executed quickly with strong ROI

### 2. Time-Sensitive Ideas
Content that should be published in next 7-14 days

### 3. P0 Ideas (Critical for Q4 Goals)
Strategic priorities aligned with current business objectives

### 4. By Persona
- Executive Sponsor / CHRO
- L&D Manager
- Operations Leader
- IT/InfoSec
- Line Manager
- Global Mobility Manager

### 5. By Topic Cluster
- Functional Fluency
- AI/Immersive Learning
- ROI/Hidden Costs
- Collaboration & Teams
- vs. Traditional Training
- DEI & Global Workforce

### 6. By Channel
- LinkedIn B2B
- Cold Email
- Blog/Long-form
- Whitepaper
- Newsletter
- Video/Webinar

### 7. Full Backlog (Alphabetical)
Complete list with all metadata

### 8. Statistics & Recommendations
- Backlog composition analysis
- Suggested priorities for sprint planning
- Campaign opportunities identified

---

## Metadata Enrichment

The organizer adds/validates:

**Competitive Density:**
- Low: Differentiation opportunity
- Medium: Need strong angle
- High: Saturated topic

**Source Credibility:**
- Research-backed (Josh Bersin, McKinsey, etc.)
- Field-tested (Content Vault)
- Human intuition (submissions)
- Hypothetical (untested)

**Strategic Priority:**
- P0: Critical for Q4 pipeline/revenue
- P1: Important for positioning/category building
- P2: Nice-to-have, lower urgency

**Campaign Fit:**
- Standalone: One-off content piece
- Series: Part of multi-post campaign
- Anchor: Major piece with supporting content

---

## Example Output

```markdown
# Idea Backlog - 2025-10-29

**Total Ideas:** 47
**Sources:** Research (32), Human (10), Content Vault (5)
**New Since Last Session:** 12 ideas

## Quick Wins (Low Effort, High Impact)

### Idea: The AI Accuracy Crisis - Language Training Edition
- Source: Josh Bersin Company (2025-10-26)
- Time Sensitivity: Timely (references recent BBC research)
- Effort: Low (2 hrs for LinkedIn post)
- Strategic Priority: P0
- Competitive Density: Low
- Recommended Action: Publish this week while BBC story is fresh
```

---

## When to Run This Command

**Weekly Cadence (Recommended):**
- After completing weekly research sessions
- Before sprint planning meetings
- When backlog feels disorganized

**Trigger Events:**
- Added 5+ new research ideas
- Team submitted multiple human ideas
- Content Vault has new validated insights
- Preparing for campaign planning session

---

## Output Location

**Saved to:** `/content-engine/ideas/organized-ideas/idea-backlog-[YYYY-MM-DD].md`

**Example:** `/content-engine/ideas/organized-ideas/idea-backlog-2025-10-29.md`

---

## Next Steps After Organization

1. **Review organized backlog** - Check quick wins and P0 priorities
2. **Sprint planning** - Use backlog views to select ideas for execution
3. **Curate selections** - Run `/curate-ideas` to document decisions (Phase 2)
4. **Generate PRDs** - Create detailed briefs for selected ideas (Phase 3)

---

## Success Metrics

**Per Organization Session:**
- All new ideas consolidated
- 100% metadata completeness
- Multiple filtering views created
- Clear sprint planning recommendations
- Source traceability maintained

**Quality Check:**
- Can you easily find "Quick Wins"?
- Are time-sensitive ideas flagged?
- Do topic clusters reveal campaign opportunities?
- Are statistics actionable for planning?

---

## Related Commands

- `/research-content` - Weekly content monitoring (generates research ideas)
- `/add-human-idea` - Submit human-generated ideas
- `/harvest` - Capture Content Vault insights
- `/curate-ideas` - Document sprint planning decisions (Phase 2, coming soon)
- `/generate-prd` - Create PRDs from curated ideas (Phase 3, coming soon)

---

**Ready to organize!** Run `/organize-ideas` to consolidate your idea backlog and prepare for sprint planning.
