# Immerse Content-to-Outbound Project

## Primary Objective
Transform cold outbound from generic "check us out" to content-specific campaigns referencing valuable resources. Target: 120 MQLs per quarter (doubling from 60).

## Success Metrics
- Replace 1+ generic email campaigns with content-specific campaigns
- Achieve higher CTR on content-focused emails vs current generic campaigns
- Generate measurable traffic to new gated content

## Cold Email Requirements (from Christian)
- 2-3 sentences max, no graphics/links
- 5-10 sends per domain to avoid spam flags
- Focus on "this content might help you" vs "we're awesome"

## Target Channels
- Primary: Cold email + LinkedIn
- Content must work across both channels with adaptations

## Target Personas
- HR leaders at multinationals (Mexico focus)
- L&D managers with language training budgets
- Operations leaders dealing with global team challenges

## Core Problems to Address
- Employees never build speaking fluency
- Silent team members in meetings
- Global initiatives stalling due to communication barriers
- HR defending antiquated 10% engagement programs vs Immerse's 86%

## Category Design Framework
Position IMMERSE as the **Fluency Intelligence Platform** - the world's first plug-and-play system embedded directly into the enterprise, not just another training vendor.

**Core FROTOs (FROM/TO framework):**
- FROM: Traditional Language Training → TO: Fluency Intelligence Platform
- FROM: Fake Fluency (certified on paper, paralyzed in practice) → TO: Functional Fluency (confident, fearless communication)
- FROM: Hidden Liabilities ($12,506/employee/year wasted) → TO: Plug-and-play Results (333% ROI)
- FROM: Engagement Crisis (10% participation) → TO: Employee Obsession (88% engagement, 98% immediate application)
- FROM: Generic AI Chatbots (disconnected bolt-ons) → TO: Immersive AI World (7-9x faster fluency gains)

**Problem-centric approach:** Focus on the $12,506/employee annual cost of lingering fluency gaps (7.47 hours/week lost to miscommunication), not product features.

- Reference: `project-scope-c2o-phase1/inputs-context/Category Narrative/immerse-categorynarrative-v3-10032025.md`

## Tone Guidelines
**Primary Voice:** Confident, evidence-driven, encouraging, empathetic
- Less aggressive, more humble (Christian's feedback from 2025-09-30)
- Authoritative but not preachy or condescending
- Data-driven with business focus
- Reference: `project-scope-c2o-phase1/inputs-context/Style Guide/immerse-styleguide.md`

## Cold Email Campaign Workflow (3-Stage System)

**Current Status:**
- **Manufacturing campaign (Oct 2025):** Brief, drafts, and final emails completed for HR Admin persona
- **Location:** `project-scope-c2o-phase1/outputs/cold-email-outputs/manufacturing-hradmin-20251004/`
- **Next:** Campaign send & performance tracking → Feedback analysis via `/analyze-feedback`

### Three-Stage Workflow

**Stage 1: PLANNING** (Strategic)
- **Slash Command:** `/plan-coldemail`
- **Agent:** `.claude/agents/coldemail-campaign-planner.md`
- **Prompt Template:** `project-scope-c2o-phase1/inputs-prompts/Cold Email/immerse-campaignplanning-coldemail.md`
- **Input:** User provides industry, persona, campaign objective, pain points
- **Process:** Reads category narrative, audience guide, templates, industry angles → Generates campaign brief
- **Output:** Campaign brief saved to `project-scope-c2o-phase1/outputs/cold-email-outputs/[campaign-name]/brief.md`
- **Human Review Gate:** User approves brief before drafting

**Stage 2: DRAFTING** (Execution)
- **Slash Command:** `/draft-coldemail`
- **Agent:** `.claude/agents/coldemail-drafter.md`
- **Prompt Template:** `project-scope-c2o-phase1/inputs-prompts/Cold Email/immerse-drafting-coldemail.md`
- **Input:** Campaign brief from Stage 1 (or custom brief)
- **Process:** Applies narrative arc, FROTO language, persona tailoring, format rules → Writes draft emails
- **Output:** Draft emails (JSON + Markdown) saved to `project-scope-c2o-phase1/outputs/cold-email-outputs/[campaign-name]/draft-v1.md` and `.json`
- **Human Review Gate:** User approves drafts before editing

**Stage 3: EDITING** (Refinement)
- **Slash Command:** `/edit-coldemail`
- **Agent:** `.claude/agents/coldemail-editor.md`
- **Prompt Template:** `project-scope-c2o-phase1/inputs-prompts/Cold Email/immerse-editing-coldemail.md`
- **Input:** Draft emails from Stage 2
- **Process:**
  1. Tone audit: Remove aggressive language, ADD WARMTH & EMPATHY
  2. Stat accuracy check against style guide
  3. Format compliance (2-3 sentences, no em-dashes, human CTAs)
  4. Scoring rubric (5 criteria, must score 4+/5 in all)
- **Critical Tone Requirements (2025-10-04 update):**
  - **Acknowledge struggle FIRST:** Open with "I get it" / "I know" / "I understand"
  - **Frame as shared challenges:** Not accusations or finger-pointing
  - **Position as helper:** "I put together X to help you" (not salesperson)
  - **Human CTAs:** "Let me know if you'd like the PDF" (NOT "Reply 'calculator'")
  - **No em-dashes (—):** Replace with colons, commas, periods
  - **Industry-specific context:** Manufacturing = shift handoffs/safety, etc.
- **Output:** Polished emails saved to `project-scope-c2o-phase1/outputs/cold-email-outputs/[campaign-name]/final-v1.md` and `.json`
- **Final Review:** Ready for Christian's approval and CRM upload

### How to Use the Workflow

**Option 1: Slash Commands (Recommended)**
```
User: /plan-coldemail
→ Agent asks for missing inputs → Generates brief → Saves to outputs/cold-email-outputs/

User: /draft-coldemail
→ Agent uses brief from Stage 1 → Writes emails → Saves to outputs/cold-email-outputs/

User: /edit-coldemail
→ Agent refines drafts → Polishes tone → Saves final to outputs/cold-email-outputs/
```

**Option 2: Manual Prompts**
- Copy prompt from `project-scope-c2o-phase1/inputs-prompts/Cold Email/[stage].md`
- Fill in user input template
- Run prompt manually in Claude Code or claude.ai
- Save output to `project-scope-c2o-phase1/outputs/cold-email-outputs/`

**Option 3: External Systems (claude.ai Projects)**
- Upload context files to project knowledge
- Use prompts (they have dual-mode instructions for Claude Code vs. claude.ai)
- Manually save outputs

### File Naming Convention
- Campaign name: `[industry]-[persona]-[YYYYMMDD]`
- Brief: `project-scope-c2o-phase1/outputs/cold-email-outputs/[campaign-name]/brief.md`
- Draft: `project-scope-c2o-phase1/outputs/cold-email-outputs/[campaign-name]/draft-v1.md` and `.json`
- Final: `project-scope-c2o-phase1/outputs/cold-email-outputs/[campaign-name]/final-v1.md` and `.json`

### Legacy Tone Review Agent
The `cold-email-tone-reviewer` agent (in `.claude/agents/`) is still available for standalone tone review, but the new **Stage 3: EDITING** workflow now includes comprehensive tone review, so this agent is primarily for backward compatibility.

---

## LinkedIn Campaign Workflow (3-Stage System)

**Current Status:**
- **System:** Fully operational as of 2025-10-10
- **First Campaign:** Calculator lead magnet campaign (recommended starting point)
- **Next:** Launch first campaign → Performance tracking → Feedback analysis via `/analyze-feedback`

### Three-Stage Workflow

**Stage 1: PLANNING** (Strategic)
- **Slash Command:** `/plan-linkedin`
- **Agent:** `.claude/agents/linkedin-campaign-planner.md`
- **Prompt Template:** `project-scope-c2o-phase1/inputs-prompts/LinkedIn/immerse-campaignplanning-linkedin.md`
- **Input:** User provides campaign theme, persona, objective, timeframe
- **Process:** Reads category narrative, audience guide, LinkedIn best performers, lead magnet → Generates editorial calendar
- **Output:** Campaign brief saved to `project-scope-c2o-phase1/outputs/linkedin-outputs/[campaign-name]/brief.md`
- **Human Review Gate:** User approves brief before drafting

**Stage 2: DRAFTING** (Execution)
- **Slash Command:** `/draft-linkedin`
- **Agent:** `.claude/agents/linkedin-drafter.md`
- **Prompt Template:** `project-scope-c2o-phase1/inputs-prompts/LinkedIn/immerse-drafting-linkedin.md`
- **Input:** Campaign brief from Stage 1 (or custom brief)
- **Process:** Applies proven LinkedIn templates (Personal Achievement Story, Industry Insight Revelation, Problem-Solving Narrative), FROTO language, persona tailoring → Writes post drafts
- **Output:** Draft posts (JSON + Markdown) saved to `project-scope-c2o-phase1/outputs/linkedin-outputs/[campaign-name]/draft-v1.md` and `.json`
- **Human Review Gate:** User approves drafts before editing

**Stage 3: EDITING** (Refinement)
- **Slash Command:** `/edit-linkedin`
- **Agent:** `.claude/agents/linkedin-editor.md`
- **Prompt Template:** `project-scope-c2o-phase1/inputs-prompts/LinkedIn/immerse-editing-linkedin.md`
- **Input:** Draft posts from Stage 2
- **Process:**
  1. Tone audit: Remove aggressive language, ADD personal & authentic voice
  2. Stat accuracy check against style guide
  3. Format compliance (word counts, hashtags, CTAs, hooks)
  4. Scoring rubric (5 criteria, must score 4+/5 in all)
- **Critical Tone Requirements:**
  - **Personal and authentic:** First-person storytelling, genuine voice
  - **Emotion + data blend:** Heart + metrics (not just data dumps)
  - **Gratitude and community focus:** Acknowledge partners, learners, team
  - **Mission-driven language:** Social impact, human connection
  - **Confident but humble:** Evidence-driven, not preachy
- **Output:** Polished posts saved to `project-scope-c2o-phase1/outputs/linkedin-outputs/[campaign-name]/final-v1.md` and `.json`
- **Final Review:** Ready for Christian's approval and scheduling

### How to Use the Workflow

**Option 1: Slash Commands (Recommended)**
```
User: /plan-linkedin
→ Agent asks for missing inputs → Generates editorial calendar → Saves to outputs/linkedin-outputs/

User: /draft-linkedin
→ Agent uses brief from Stage 1 → Writes posts using proven templates → Saves to outputs/linkedin-outputs/

User: /edit-linkedin
→ Agent refines drafts → Polishes tone & brand fit → Saves final to outputs/linkedin-outputs/
```

**Option 2: Manual Prompts**
- Copy prompt from `project-scope-c2o-phase1/inputs-prompts/LinkedIn/[stage].md`
- Fill in user input template
- Run prompt manually in Claude Code or claude.ai
- Save output to `project-scope-c2o-phase1/outputs/linkedin-outputs/`

**Option 3: External Systems (claude.ai Projects)**
- Upload context files to project knowledge
- Use prompts (they have dual-mode instructions for Claude Code vs. claude.ai)
- Manually save outputs

### File Naming Convention
- Campaign name: `[theme]-linkedin-[YYYYMMDD]`
- Brief: `project-scope-c2o-phase1/outputs/linkedin-outputs/[campaign-name]/brief.md`
- Draft: `project-scope-c2o-phase1/outputs/linkedin-outputs/[campaign-name]/draft-v1.md` and `.json`
- Final: `project-scope-c2o-phase1/outputs/linkedin-outputs/[campaign-name]/final-v1.md` and `.json`

**Example campaign name:** `calculator-leadmagnet-linkedin-20251010`

### LinkedIn Post Requirements

**Long-Form Posts (200-350 words):**
- Hook from proven patterns (celebration, personal reflection, milestone storytelling)
- Personal context or story (first-person)
- Bullet list or key highlights (3-5 points)
- Closing gratitude/CTA
- 3-10 relevant hashtags at end
- Visual/asset recommendation

**Short Insights (80-130 words):**
- Hook from proven patterns
- Key insight or story
- Clear CTA
- 3-10 hashtags
- Visual/asset recommendation

**Polls:**
- Engaging question with 4 options
- 3-day duration
- Caption tying results to campaign objective
- Link in post and pinned comment strategy

### LinkedIn Best Practices Enforcement

- Hook patterns from proven best performers
- Personal, authentic storytelling (first-person)
- Emotion + data blend (heart + metrics)
- Mission-driven language
- 3-10 hashtags at end (NOT throughout post)
- Clear CTA placement
- Visual/asset pairing
- Line breaks for readability
- Emoji usage (sparingly, for celebration only)

### First Campaign: Calculator Lead Magnet

**Recommended starting point:**
- **Theme:** Calculator Lead Magnet - Outcomes-First ROI Storytelling
- **Post Mix:** 1 long-form, 4 short insights, 2 polls (7 posts total over 2 weeks)
- **Primary CTA:** Try the calculator → get your personalized PDF
- **Hook Patterns:** Personal reflection, Milestone storytelling, Problem-solving narrative
- **Templates:** Problem-Solving Narrative (long), Industry Insight Revelation, Industry Topic/Commentary (short)

---

## Feedback Analysis System (Compounding Intelligence)

### System Purpose
Automatically extract insights from feedback sources (meetings, campaign data, approved outputs) and update the 5 canonical input files to compound content quality over time. The canonical files ARE the intelligence - updates are applied directly to source files, not stored separately.

### Execution Command

**Slash Command:**
```
/analyze-feedback [path-to-feedback-source]
```

**Required Parameter:**
- `[path-to-feedback-source]` - Absolute path to feedback source file (meeting transcript, campaign data document, etc.)

**Example:**
```
/analyze-feedback meetings/christian-meeting-2025-10-03.md
```

**What This Does:**
Orchestrates 5 specialized agents in sequence to analyze feedback → review files → propose updates → apply changes → create historical log.

### The 5-Agent Workflow

**AGENT 1: feedback-extractor**
- **Location:** `.claude/agents/feedback-extractor.md`
- **Task:** Extract structured insights from feedback source
- **Input:** Feedback source file (meeting transcript, campaign data, etc.)
- **Process:**
  1. Read feedback source completely
  2. Categorize insights: What Worked ✅ / What Didn't Work ❌ / Strategic Changes 🔄 / Gaps Identified
  3. Apply triangulation scoring: Qualitative + Quantitative = ⭐⭐⭐ (highest priority)
  4. Map each insight to which canonical file(s) it affects
- **Output:** Structured feedback summary with prioritized insights
- **Success Criteria:** Every insight has clear signal strength (qual/quant/both) and target file(s) identified

**AGENT 2: file-reviewer**
- **Location:** `.claude/agents/file-reviewer.md`
- **Task:** Review current state of 5 canonical input files
- **Files to Read (MUST read all 5):**
  1. `project-scope-c2o-phase1/inputs-context/Templates/coldemail-templates/cold-email-templates.md`
  2. `project-scope-c2o-phase1/inputs-context/Style Guide/immerse-styleguide.md`
  3. `project-scope-c2o-phase1/inputs-context/Audience/immerse-audienceguide.md`
  4. `project-scope-c2o-phase1/inputs-context/Audience/target-accounts-by-industry.md`
  5. `project-scope-c2o-phase1/inputs-context/Lead Magnet/immerse-leadmagnet.md`
- **Process:**
  1. Use Read tool on each file
  2. Document current sections, last updated dates
  3. Identify gaps in each file
  4. Check cross-file consistency
- **Output:** Structured summary of current file states with gaps/strengths noted
- **Success Criteria:** Complete picture of "current state" before proposing changes

**AGENT 3: update-proposer**
- **Location:** `.claude/agents/update-proposer.md`
- **Task:** Compare feedback insights vs current file state and propose specific edits
- **Input:** Outputs from Agent 1 (feedback) + Agent 2 (file state)
- **Process:**
  1. Map feedback insights to file gaps/changes needed
  2. Draft specific before/after edits with exact text
  3. Prioritize by signal strength (⭐⭐⭐ triangulated → ⭐⭐ strategic → ⭐ qualitative → gap filling)
  4. Generate proposal document with rationale for each change
- **Output:** Prioritized update proposals with before/after diffs
- **CRITICAL RULE:** NEVER propose updates to `immerse-categorynarrative-v3-10032025.md` (READ-ONLY file)
- **Approval Gate:** STOP and present proposals to user for review before proceeding to Agent 4
- **Success Criteria:** Every proposal has clear rationale, exact old/new text, priority level, and target file location

**AGENT 4: update-applier**
- **Location:** `.claude/agents/update-applier.md`
- **Task:** Apply approved updates using Edit tool
- **Input:** User-approved updates from Agent 3 (all, selective, or rejected)
- **Process:**
  1. Parse which updates were approved
  2. For each approved update:
     - Read target file first (verify old_string still exists)
     - Use Edit tool with exact old_string → new_string from proposal
     - Capture success/failure for each edit
  3. Report results
- **Safety Rules:**
  - ALWAYS read file before editing to verify current state
  - Use EXACT strings from proposals (no modifications)
  - If old_string not found, report failure and continue with remaining updates
  - NEVER guess or improvise text replacements
- **Output:** Application report listing successes/failures with file paths
- **Success Criteria:** All approved updates attempted; clear success/failure reporting; modified file paths documented

**AGENT 5: analysis-logger**
- **Location:** `.claude/agents/analysis-logger.md`
- **Task:** Create comprehensive dated historical record
- **Input:** Outputs from all 4 previous agents
- **Process:**
  1. Synthesize key insights across all agents
  2. Document what changed and why
  3. Assess immediate + long-term impact
  4. Create recommendations for next analysis
  5. Save to tracking directory with date + source slug
- **Output File Path:** `/tracking/feedback-analysis/analysis-[YYYY-MM-DD]-[source-slug].md`
- **Filename Pattern:**
  - Date: `YYYY-MM-DD` format
  - Source slug: Short descriptor (e.g., `christian-meeting-oct3`, `manufacturing-campaign-results`, `linkedin-ab-test`)
- **Log Structure (REQUIRED sections):**
  1. Executive Summary
  2. Source Information
  3. Key Insights Extracted (What Worked / What Didn't / Strategic Changes)
  4. Files Reviewed
  5. Proposed Updates
  6. Updates Applied
  7. Impact Assessment
  8. Preserved Quotes
  9. Recommendations for Next Analysis
  10. Workflow Metadata
- **Success Criteria:** Standalone readable log that can be understood 6 months later without reading source materials

### File Update Rules (Channel-Aware Processing)

**CRITICAL: Channel Applicability**
The feedback analysis system uses channel tagging to prevent cross-contamination between content types. For example:
- Cold email feedback about "2-3 sentences" should NOT update LinkedIn templates where 200-350 words is standard
- LinkedIn feedback about "personal storytelling" should NOT override cold email's "question hook" requirement
- Universal feedback about "tone" or "stats" SHOULD update the shared Style Guide

**✅ CHANNEL-SPECIFIC FILES (Isolate channel-specific feedback):**
- `cold-email-templates.md` - Cold Email only
- `linkedin-best-performers-context.md` - LinkedIn only
- `blog-templates.md` - Blog only

**✅ UNIVERSAL FILES (Apply cross-channel feedback):**
- `immerse-styleguide.md` - All channels (tone, voice, approved claims, vocabulary)
- `immerse-audienceguide.md` - All channels (personas, ICP, buying triggers)
- `target-accounts-by-industry.md` - All channels (industry angles, pain points)
- `immerse-leadmagnet.md` - All channels (calculator positioning, CTA language)

**⛔ NEVER UPDATE (read-only source of truth):**
- `immerse-categorynarrative-v3-10032025.md` - Category design (client updates only)

**Rationale:** Category narrative is updated manually by client, then other files are updated to align with it. NEVER reverse this flow. Channel-specific files prevent format/constraint conflicts.

### Priority Scoring System

Use this hierarchy when proposing updates:

**⭐⭐⭐ HIGHEST PRIORITY: Triangulated Insights**
- **Definition:** Qualitative feedback + Quantitative performance data both point to same conclusion
- **Example:** Client approved "shift handoff" messaging AND campaign with that messaging got 15% reply rate (vs 8% baseline)
- **When to use:** Only when you have BOTH qual AND quant signals aligned
- **Impact:** Highest confidence these changes will improve performance

**⭐⭐ HIGH PRIORITY: Strategic Changes**
- **Definition:** Updates to align with strategic shifts (category narrative changes, new terminology, major positioning pivots)
- **Example:** Category narrative now uses "FluencyOps" but style guide still says "Fluency Enablement"
- **When to use:** When canonical source (category narrative) has changed and other files need to sync
- **Impact:** Maintains consistency across all content generation

**⭐ MEDIUM PRIORITY: Strong Qualitative Signals**
- **Definition:** Client explicitly approved/rejected language, tone violations flagged, new pain points discovered
- **Example:** Christian said "too aggressive, need more humble tone" during meeting
- **When to use:** When client feedback is explicit and actionable but no performance data yet
- **Impact:** Prevents known issues in future content

**LOWER PRIORITY: Gap Filling**
- **Definition:** Adding missing sections, completing incomplete information, clarifying undefined terms
- **Example:** Lead magnet file missing calculator field definitions
- **When to use:** When information is missing but not tied to specific feedback
- **Impact:** Completeness and documentation quality

### Feedback Source Types

The system can analyze these input types:

**Type 1: Meeting Transcripts**
- Client reviews content and provides strategic feedback
- Output approvals/rejections with rationale
- Tone concerns, messaging pivots, positioning changes
- Example: `/analyze-feedback meetings/christian-meeting-2025-10-03.md`

**Type 2: Campaign Performance Data**
- Reply rates, CTR, conversion metrics by variant
- A/B test results (winning vs losing)
- Engagement metrics (open rates, response quality)
- Example: `/analyze-feedback campaign-data/manufacturing-campaign-results-2025-10.md`

**Type 3: Approved Outputs**
- Content that client greenlit for use
- Patterns to extract and replicate
- Successful messaging/tone/structure
- Example: `/analyze-feedback outputs/manufacturing-emails-approved-final.md`

**Type 4: A/B Test Results**
- Winning vs losing variants with performance data
- Statistical significance of results
- Patterns across multiple tests
- Example: `/analyze-feedback ab-tests/subject-line-test-oct-2025.md`

### Analysis Log Storage

**Directory:** `/tracking/feedback-analysis/`

**Filename Format:** `analysis-[YYYY-MM-DD]-[source-slug].md`

**Source Slug Examples:**
- Meeting: `christian-meeting-oct3`, `christian-strategy-session`
- Campaign: `manufacturing-campaign-results`, `linkedin-test-1`
- A/B test: `email-subject-ab-test`, `cta-variant-test`
- Approved output: `approved-manufacturing-emails`

**Keep slugs:** Short (2-4 words), descriptive, lowercase with hyphens

### Compounding Effect

**How It Works:**
1. Session 1: Analyze meeting → Update style guide with "human & distinct" tone
2. Session 2: Analyze campaign → See "human" tone increased replies 20% → Update templates with specific proven examples
3. Session 3: Analyze next meeting → Client loves tone → Update audience guide with messaging strategy
4. Session 4: Next campaign uses accumulated learnings → Better performance → Extract new patterns → Update files again

**Result:** Each file gets progressively better. Content generated in Month 6 is dramatically better than Month 1 because intelligence compounds in the files themselves.

### When to Execute `/analyze-feedback`

**TRIGGER CONDITIONS:**

**Condition 1:** After client meetings where Christian reviews content or provides strategic feedback
- **Signal:** Meeting notes contain content approvals, rejections, tone feedback, positioning changes
- **Action:** Run `/analyze-feedback [meeting-transcript-path]` within 24 hours while feedback is fresh

**Condition 2:** After campaign sends when performance data is available
- **Signal:** Reply rates, CTR, conversion data for email/LinkedIn campaigns available
- **Action:** Run `/analyze-feedback [campaign-data-path]` to capture performance patterns
- **Value:** Enables triangulated insights (qual + quant)

**Condition 3:** After A/B tests complete
- **Signal:** Statistical significance achieved, winning variant identified
- **Action:** Run `/analyze-feedback [ab-test-results-path]` to extract winning patterns

**Condition 4:** When client approves outputs
- **Signal:** Christian greenlights specific emails, posts, or campaigns for use
- **Action:** Run `/analyze-feedback [approved-outputs-path]` to extract what worked

**Frequency:** As often as feedback is available. Each session compounds value.

### Historical Reference: First Analysis

**Date:** 2025-10-04
**Source:** Christian meeting transcript (Oct 3, 2025)
**Log:** `/tracking/feedback-analysis/analysis-2025-10-04-christian-meeting-oct3.md`

**Updates Applied (5 total):**
1. Enhanced Executive Sponsor persona with CHRO context (CHRO is ultimate decision maker)
2. Reprioritized buying triggers (monthly HR meetings = PRIMARY, annual renewals = SECONDARY)
3. Foregrounded business impact metrics (34% time-to-proficiency, 5.2% onboarding reduction)
4. Added "human & distinct" tone to style guide (relational/emotional, not just data-driven)
5. Clarified language to avoid (aggressive, accusatory, condescending examples)

**Impact on Future Content:**
- Cold emails emphasize monthly HR pain points (PRIMARY urgency)
- Content leads with business performance before engagement metrics
- Tone is more empathetic/relational
- CHRO messaging references monthly face-to-face meetings

**Next Recommended Analysis:** After manufacturing campaign sends, run with performance data to enable triangulation (qual + quant alignment).

### Error Handling

**If feedback source file not found:**
- Error: "Cannot read feedback source at [path]"
- Action: Verify file path is absolute and file exists

**If old_string not found during update application:**
- Error: "Could not find exact match for old text in [file]"
- Cause: File was edited after proposal generated
- Solution: Re-run file-reviewer → update-proposer with current file state

**If multiple matches for old_string:**
- Error: "Multiple matches found for old text"
- Cause: Proposal didn't include enough context
- Solution: Add more surrounding text to old_string in proposal

**If user rejects all proposals:**
- Action: analysis-logger still creates log documenting proposed changes (even if not applied)
- Rationale: Captures the analysis for future reference

### Success Metrics

**Per-Session Success:**
- ✅ All 5 agents complete without errors
- ✅ Proposals have clear rationale and exact text
- ✅ User approval obtained before applying changes
- ✅ All approved edits attempted (track success/failure rate)
- ✅ Analysis log saved with complete documentation

**System-Level Success (over time):**
- ✅ Canonical files progressively improve (measurable by content quality scores)
- ✅ Analysis logs enable pattern detection across sessions
- ✅ Triangulated insights emerge (qual + quant alignment)
- ✅ Content generation output quality improves without manual intervention
- ✅ Historical decisions are documented and traceable

---

## File Organization

**Stage-Specific Prompts:**
```
project-scope-c2o-phase1/inputs-prompts/
  Cold Email/
    - immerse-campaignplanning-coldemail.md (Stage 1: Planning)
    - immerse-drafting-coldemail.md (Stage 2: Drafting)
    - immerse-editing-coldemail.md (Stage 3: Editing)
  LinkedIn/
    - immerse-campaignplanning-linkedin.md (Stage 1: Planning)
    - immerse-drafting-linkedin.md (Stage 2: Drafting)
    - immerse-editing-linkedin.md (Stage 3: Editing)
```

**Claude Code Slash Commands:**
```
/.claude/commands/
  Cold Email:
    - plan-coldemail.md (triggers /plan-coldemail)
    - draft-coldemail.md (triggers /draft-coldemail)
    - edit-coldemail.md (triggers /edit-coldemail)
  LinkedIn:
    - plan-linkedin.md (triggers /plan-linkedin)
    - draft-linkedin.md (triggers /draft-linkedin)
    - edit-linkedin.md (triggers /edit-linkedin)
  Feedback System:
    - analyze-feedback.md (triggers /analyze-feedback)
```

**Claude Code Agents:**
```
/.claude/agents/
  Cold Email:
    - coldemail-campaign-planner.md (used by /plan-coldemail)
    - coldemail-drafter.md (used by /draft-coldemail)
    - coldemail-editor.md (used by /edit-coldemail)
    - cold-email-tone-reviewer.md (legacy - for standalone tone review)
  LinkedIn:
    - linkedin-campaign-planner.md (used by /plan-linkedin)
    - linkedin-drafter.md (used by /draft-linkedin)
    - linkedin-editor.md (used by /edit-linkedin)
  Feedback System:
    - feedback-extractor.md (used by /analyze-feedback)
    - file-reviewer.md (used by /analyze-feedback)
    - update-proposer.md (used by /analyze-feedback)
    - update-applier.md (used by /analyze-feedback)
    - analysis-logger.md (used by /analyze-feedback)
```

**Foundational Context:**
```
project-scope-c2o-phase1/inputs-context/
  Category Narrative/
    - immerse-categorynarrative-v3-10032025.md (READ ONLY - canonical source)
  Style Guide/
    - immerse-styleguide.md (consolidated brand guide - UNIVERSAL)
  Audience/
    - immerse-audienceguide.md (personas, ICP, proof points - UNIVERSAL)
    - target-accounts-by-industry.md (industry angles - UNIVERSAL)
  Lead Magnet/
    - immerse-leadmagnet.md (calculator positioning - UNIVERSAL)
  Templates/
    - coldemail-templates/cold-email-templates.md (COLD EMAIL ONLY)
    - linkedin-templates/linkedin-best-performers-context.md (LINKEDIN ONLY)
    - blog-templates/blog-templates.md (BLOG ONLY - if applicable)
```

**Campaign Outputs:**
```
project-scope-c2o-phase1/outputs/
  cold-email-outputs/[campaign-name]/
    - brief.md (from Stage 1: Planning)
    - draft-v1.md and draft-v1.json (from Stage 2: Drafting)
    - final-v1.md and final-v1.json (from Stage 3: Editing)

  linkedin-outputs/[campaign-name]/
    - brief.md (from Stage 1: Planning)
    - draft-v1.md and draft-v1.json (from Stage 2: Drafting)
    - final-v1.md and final-v1.json (from Stage 3: Editing)

  cold-email-outputs/
    - SYSTEM-OVERVIEW.md (non-technical stakeholder guide to system capabilities)
```

## Key Context Files Reference

**IMPORTANT: Category Narrative Protection**
⚠️ `project-scope-c2o-phase1/inputs-context/Category Narrative/immerse-categorynarrative-v3-10032025.md` is the **CANONICAL SOURCE OF TRUTH** for category positioning. **NEVER edit this file.** It should only be READ for reference.

**Category Narrative (FluencyOps positioning):**
`project-scope-c2o-phase1/inputs-context/Category Narrative/immerse-categorynarrative-v3-10032025.md` (READ ONLY - DO NOT EDIT)

**Brand Voice & Style:**
`project-scope-c2o-phase1/inputs-context/Style Guide/immerse-styleguide.md` (consolidated brand guide)

**Target Personas:**
`project-scope-c2o-phase1/inputs-context/Audience/immerse-audienceguide.md`

**Lead Magnet (Calculator):**
`project-scope-c2o-phase1/inputs-context/Lead Magnet/immerse-leadmagnet.md`

**Industry Personalization:**
`project-scope-c2o-phase1/inputs-context/Audience/target-accounts-by-industry.md`

**Cold Email Templates:**
`project-scope-c2o-phase1/inputs-context/Templates/coldemail-templates/cold-email-templates.md`

**LinkedIn Templates:**
`project-scope-c2o-phase1/inputs-context/Templates/linkedin-templates/linkedin-best-performers-context.md`

**Meeting Notes:**
`meetings/` (meeting transcripts and agendas)

## Time Tracking Automation
IMPORTANT: When McB mentions ANY of these trigger phrases, automatically update the time tracking:

### Trigger Phrases:
- "log [X] hours" or "worked [X] hours"
- "track time for [activity]"
- "add to tracking" or "update tracking"
- "I spent [time] on [task]"
- "session complete" or "work session done"
- Any mention of billable work or deliverables completed

### Auto-Tracking Process:
1. ALWAYS ask for clarification if hours/activity unclear
2. Add entry to /tracking/project-tracking.md in this format:
   ```
   | YYYY-MM-DD | Hours | Category | Key Deliverables | Notes | Expenses | Status |
   ```
3. Generate CSV export automatically: `cd /tracking && python3 export-to-csv.py`
4. Confirm entry added and total hours updated

### Categories to Use:
- Discovery (meetings, research, planning)
- Content Creation (blogs, emails, templates)
- Framework Development (systems, processes, tools)
- Strategy (analysis, recommendations)
- Administrative (tracking, reporting, setup)

### Status Options:
- Completed (work finished)
- In Progress (ongoing work)
- Pending (planned work)

### Example Usage:
- "Log 2 hours" → I'll ask what you worked on
- "Worked 1.5 hours on content creation" → Auto-added to tracking
- "Session complete" → I'll ask for time/work details
- "Add to tracking: 3 hours strategy work" → Added automatically

---

## Notes

- **LinkedIn campaigns:** Workflow fully operational as of 2025-10-10. Recommended first campaign: Calculator lead magnet.
- **Phase 2 Industries:** BPOs, Oil & Energy, IT Services, Hospitality, Technology (after manufacturing proves out)
- **Future enhancement:** Account-based personalization using Weiser tool for company-specific financial data
- **System Architecture:** Multi-channel content generation engine with shared universal context files and channel-specific templates