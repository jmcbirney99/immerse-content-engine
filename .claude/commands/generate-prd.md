# Generate PRD Command

Transform curated ideas from the organized backlog into comprehensive Production-Ready Documents (PRDs) for content execution.

---

## Usage

```
/generate-prd
```

When you run this command, you'll be guided through PRD generation:

1. **Select idea** - Provide idea title or identifier from organized backlog
2. **PRD generation** - Agent reads idea + context files + Content Vault
3. **PRD saved** - Complete document ready for sprint planning
4. **Summary provided** - Key details and next steps

---

## What This Command Does

The PRD generator:

**Reads your organized idea backlog:**
- Locates the specific idea you selected
- Extracts all metadata (persona, channel, topic, timing, effort, etc.)
- Pulls original research context if from `/research-content`

**Loads universal context:**
- Category Narrative (for positioning)
- Style Guide (for FROTO language and voice/tone)
- Audience Guide (for persona pain points)
- Metadata Taxonomy (for consistent tagging)

**Checks Content Vault:**
- Filters for field-tested language by persona/industry/topic
- Includes validated objections and responses
- Incorporates patterns with signal strength (⭐⭐ or ⭐⭐⭐)

**Generates complete PRD with:**
1. Core message and hook variations (3-5 options)
2. Positioning and category narrative application
3. FROTO language guardrails
4. Content Vault insights (if available)
5. Channel-specific guidance (detailed for LinkedIn/Email, high-level for others)
6. AI brainstorming prompts (copy-paste ready)
7. Execution details and success metrics
8. References to all source materials

---

## PRD Output Structure

Your PRD will include:

### 1. PRD Metadata
- Unique ID, title, status, source, priority

### 2. Content Overview
- Objective, source idea summary, target audience

### 3. Core Message
- **3-5 hook variations** (question, stat-first, story, bold statement)
- Key stat/evidence with source
- Main argument
- Call-to-action

### 4. Positioning & Context
- Old World → New World → Outcome → Choice
- Voice & tone guidance
- FROTO language (approved terms vs. avoid)

### 5. Content Vault Insights
- Field-tested customer language
- Objections to pre-handle
- Validated patterns (⭐⭐ or ⭐⭐⭐)

### 6. Channel-Specific Guidance
- **LinkedIn B2B:** Post type, template reference, requirements, next steps
- **Cold Email:** Sequence recommendation, hard rules, question hooks
- **Other Channels:** High-level guardrails + AI brainstorm prompts

### 7. AI Brainstorming Companion
- **Context packet** to paste into Claude/ChatGPT
- **Example prompts** for hook development, structure, objection handling
- **Quick reference cards** (always use / never use / tone check)

### 8. Execution Details
- Effort estimate, assets needed, dependencies
- Success metrics, campaign fit, timing
- Competitive context

### 9. References
- All context files used
- Source idea location
- Content Vault files

### 10. Status & Next Steps
- Current status, next action, notes

---

## Example Usage

**Simple:**
```
/generate-prd
> Idea: "The AI Accuracy Crisis - Why Language Training Must Get It Right"
> Additional context: Focus on LinkedIn as primary channel
```

**Output:**
- PRD ID: `prd-ai-accuracy-crisis-2025-10-29`
- File: `/content-engine/prds/prd-ai-accuracy-crisis-2025-10-29/prd.md`
- Hook variations: 5 options generated
- Channel: LinkedIn post type recommended
- Content Vault: 3 validated insights incorporated
- AI prompts: Ready for brainstorming

---

## When to Use This Command

**After sprint planning** when you've:
- ✅ Reviewed organized idea backlog
- ✅ Selected 2-3 ideas for execution
- ✅ Aligned team on priorities

**Before execution** to:
- Generate comprehensive brief for team
- Create hook variations to test
- Provide guardrails for channel experts
- Enable AI brainstorming while staying on-brand

---

## How the PRD Will Be Used

**By the team:**
1. **Sprint planning:** Review PRD to align on core message
2. **During execution:** Reference PRD to stay anchored to insight
3. **For brainstorming:** Paste AI prompts into LLMs
4. **Channel experts:** Use guardrails while owning their craft

**Workflow integration:**
- **LinkedIn:** Use PRD → Run `/plan-linkedin` → `/draft-linkedin`
- **Cold Email:** Use PRD → Run `/plan-coldemail` → `/draft-coldemail`
- **Other channels:** Use PRD guardrails → Expert creates assets → Review against PRD

---

## Output Location

PRDs are saved to:

```
/content-engine/prds/
└── [prd-id]/
    └── prd.md
```

**PRD ID format:** `prd-[slug-from-title]-[YYYY-MM-DD]`

**Example:**
```
/content-engine/prds/prd-ai-accuracy-crisis-2025-10-29/prd.md
/content-engine/prds/prd-supermanager-communication-gap-2025-10-30/prd.md
```

---

## Success Metrics

**Per PRD:**
- ✅ All sections complete (no placeholders)
- ✅ 3-5 hook variations generated
- ✅ Content Vault insights incorporated (when available)
- ✅ Channel guidance appropriate
- ✅ AI brainstorm prompts copy-paste ready
- ✅ FROTO language applied consistently

**Quality check:**
- Can team execute without additional questions?
- Are hooks specific to this idea (not generic)?
- Do guardrails keep AI brainstorming on-brand?
- Does PRD anchor team to core insight?

---

## Tips for Best Results

**Selecting ideas:**
- Choose ideas with clear Immerse angle
- Prioritize ideas with Content Vault insights (field-tested language)
- Consider time sensitivity (timely ideas first)

**Using the PRD:**
- Review in sprint planning before execution
- Paste AI brainstorm prompts into Claude/ChatGPT for variations
- Let channel experts own format decisions within guardrails
- Update PRD with learnings after execution

**Integration with existing workflows:**
- For LinkedIn/Cold Email: PRD provides context → Run existing commands
- For other channels: PRD provides guardrails → Expert creates assets

---

## Related Commands

**Input sources:**
- `/research-content` - Generate ideas from research
- `/add-human-idea` - Submit human-generated ideas
- `/harvest` - Capture Content Vault insights
- `/organize-ideas` - Consolidate ideas into backlog

**Execution:**
- `/plan-linkedin` - Plan LinkedIn campaign using PRD
- `/draft-linkedin` - Draft LinkedIn posts
- `/plan-coldemail` - Plan cold email campaign using PRD
- `/draft-coldemail` - Draft cold emails

---

## Reference Files

**Agent:** `.claude/agents/prd-generator.md` - Full agent specification
**Template:** `/content-engine/prds/PRD-TEMPLATE.md` - PRD structure
**Backlog:** `/content-engine/ideas/organized-ideas/idea-backlog-[latest-date].md` - Source ideas

---

**Ready to generate PRDs!** Run `/generate-prd` to transform a curated idea into an execution-ready brief.
