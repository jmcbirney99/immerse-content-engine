# Meeting Agendas — Immerse Content-to-Outbound Project

This document tracks agendas for working sessions between McB and Christian to review campaign outputs and iterate on the content generation engine.

---

## Meeting: Review First Version of Campaign Engine Outputs
**Date:** 2025-09-29
**Participants:** Christian (Immerse), Jon McBirney (McB)
**Duration:** ~1 hour
**Recording/Transcript:** `Review Outputs and Inputs | Immerse | Christian + Mcb2025-09-29T21:32:56.422Z`

### Meeting Objectives
1. Review campaign outputs (LinkedIn posts + cold email drafts) from first engine run
2. Identify which inputs drove output quality and what needs refinement
3. Establish feedback loop workflow for future iterations
4. Align on category positioning updates (Fluency Enablement → FluencyOps)

### Agenda

#### 1. Review Outputs (Plans + Drafts)

**Cold Email Campaign:**
- File: `coldemail_campaign_planv1.md`
- 5-email sequence focused on ROI calculator lead magnet
- Review: Subject lines, email body copy (2-3 sentence constraint), CTAs
- Key question: Does calculator positioning create enough specificity vs generic value props?

**LinkedIn Campaign:**
- Files: `immerse_linkedin_campaign_planv1.md` and `immerse_linkedin_campaign_planv2.md`
- Plan v1: Based on Immerse's best-performing posts analysis
- Plan v2: Based on generic LinkedIn templates
- Drafts: 7 posts from planv1 (post-001 through post-007), 3 posts from planv2 (post-201 through post-203)
- Review: Hook effectiveness, brand voice alignment, lead magnet integration

**Note for Transcript:** Explicitly state which file/output we're reviewing as we discuss (e.g., "Looking at Email 2 in the cold email plan...")

---

#### 2. Review Inputs That Impacted Outputs

**Layer 1: Foundational Context Files**

These are the "source of truth" documents that feed into all campaign generation:

1. **Lead Magnet Definition**
   - File: `immerse-leadmagnet.md`
   - Purpose: Defines ROI calculator positioning, value prop, HR Admin persona mapping
   - Key question: Is calculator purpose and value clear enough to generate compelling email copy?

2. **Brand Writing Style Guide**
   - File: `brand-writing-style-guide.md`
   - Purpose: Voice (expert, evidence-driven, optimistic), tone rules, sentence structure
   - Key question: Are outputs matching the "prove every claim" + "solution-oriented" directives?

3. **Audience Guide**
   - Files: `immerse-personas.md`, `immerse-audienceguide.md`
   - Purpose: HR Admin persona pain points, job stories, goals, decision criteria
   - Key question: Do emails/posts speak directly to HR Admin reporting burden and renewal defense?

4. **LinkedIn Best Performers Context**
   - File: `linkedin-best-performers-context.md`
   - Purpose: Analysis of Immerse's top posts to extract patterns (hooks, structure, topics)
   - Key question: Did planv1 outputs successfully replicate winning patterns?

5. **Cold Email Drafter Template**
   - File: `coldemail-drafter.md`
   - Purpose: Strict constraints (2-3 sentences, no links, problem-focused subjects, spammy word avoidance)
   - Key question: Are all compliance rules being followed in drafts?

6. **Category Narrative Mapping**
   - File: `map-categorynarrative+persona.md`
   - Purpose: Connects FluencyOps positioning to persona pain points
   - Key question: Is Old Way vs New Way juxtaposition coming through in outputs?

**Layer 2: Planning Files**

These are generated first, then used to create actual drafts:

1. **Cold Email Plan**
   - File: `coldemail_campaign_planv1.md`
   - Structure: Campaign overview, email sequence strategy, success metrics, post-reply flow
   - Key question: Does plan structure lead to high-quality drafts, or does plan itself need refinement?

2. **LinkedIn Plans**
   - Files: `immerse_linkedin_campaign_planv1.md`, `immerse_linkedin_campaign_planv2.md`
   - Structure: Editorial calendar, post types, hook strategies, measurement
   - Key question: Which plan approach (best performers vs templates) yields better drafts?

**Note for Transcript:** When giving feedback, reference specific Layer 1 or Layer 2 files so transcript can be used to update those files directly.

---

#### 3. Review "Last Mile" Writing Tools

**Purpose:** Show Christian tools for taking 80-90% complete drafts to 100% polish

**Tool Options:**

1. **Cursor + Claude (current workflow)**
   - Read draft → edit inline with context files loaded
   - Best for: Structural changes, rewriting sections, regenerating variants

2. **Lex (AI writing editor)**
   - Paste draft → chat with AI to refine while maintaining style guide context
   - Best for: Sentence-level polish, tone adjustments, A/B testing copy variants
   - Demo: Show how to load style guide as persistent context

3. **Google Docs + Manual Edit**
   - Traditional editing workflow
   - Best for: Team collaboration, stakeholder review

**Key Decision:** Who owns last-mile editing (McB, Christian, or Jon the BDR)?

---

#### 4. Feedback Collection & Iteration Process

**Goal:** Establish workflow for processing feedback and regenerating outputs

**Process:**
1. Review outputs and identify what's working vs what needs improvement
2. For each issue, trace back to Layer 1 or Layer 2 inputs
3. Transcript from this meeting becomes input to update context files
4. Regenerate plans and drafts with updated context
5. Review again in follow-up session

**Questions to Answer:**
- What's the most efficient feedback format? (Transcript, written notes, annotated drafts?)
- How frequently should we iterate? (After each campaign send, weekly, monthly?)
- What's the approval threshold before McB hands off to Christian for execution?

---

### Key Outcomes from This Meeting

**Category Positioning Update:**
- ✅ Christian updated category narrative from "Fluency Enablement" to **"FluencyOps"**
- New framing: Infrastructure investment (like RevOps) vs managed services vendor
- Analogy: "You don't train fluency, you rehearse it, then operationalize it"
- File updated: `IMMERSE CD for McB - 2025-09-29.md`

**Lead Magnet Strategy Refinement:**
- ✅ Calculator positioning approved for specificity (reduces cognitive load vs generic value)
- New approach: Create **visceral reaction to OLD WAY** BEFORE offering calculator as solution
- Example: RB2B's "this person was on your website today" urgency → tool offer
- Action: Update `immerse-leadmagnet.md` with "visceral reaction first" strategy

**Industry Personalization Decision:**
- ✅ Add manufacturing-specific angles to cold email (shift handoffs, safety incidents, defects)
- Three core ingredients: Category juxtaposition + Industry personalization + Calculator tool
- Action: Create `target-accounts-by-industry.md` with 7 industry email angles

**Testing Strategy:**
- Phase 1: Manufacturing only, HR Admin persona, 5-10 accounts, highly personalized
- Phase 2: Expand to BPOs, Oil & Energy, IT Services, Hospitality, Technology, Logistics
- Phase 3: Add account-specific financial data (10K research via Weiser tool)

**LinkedIn Campaign Status:**
- ⏸️ Pause LinkedIn campaign development until cold email is perfected
- Focus: Get cold email right first, then apply learnings to LinkedIn

---

### Action Items

**For McB:**
1. ✅ Update `immerse-leadmagnet.md` with visceral reaction strategy
2. ✅ Create `target-accounts-by-industry.md` with manufacturing + 6 other industry angles
3. ✅ Regenerate cold email plan v2 with FluencyOps positioning + manufacturing focus
4. ✅ Create workflow documentation (`prompt-christian-feedback-next-steps.md`)
5. ⏳ Generate actual email drafts (JSON + MD) once calculator specs finalized

**For Christian:**
1. ✅ Finalize calculator field specs with Jacob (send via Basecamp)
2. ⏳ Review peer benchmark data availability (do we have "Manufacturing avg 8-12%" engagement data?)
3. ⏳ Confirm PDF automation workflow (manual vs auto-send after reply)
4. 📅 Schedule Tuesday/Wednesday working session to review updated outputs

**For Jon (BDR):**
1. Create target list: Manufacturing companies, HR Admin/L&D Manager persona, Mexico-based multinationals
2. Apply list criteria: 10,000+ employees, 3+ offices, Spanish↔English language barrier
3. Volume: 5-10 accounts for Phase 1 test

---

### Files Referenced in This Meeting

**Outputs Reviewed:**
- `coldemail_campaign_planv1.md`
- `immerse_linkedin_campaign_planv1.md`
- `immerse_linkedin_campaign_planv2.md`
- `post-001-draft.json` through `post-007-draft.json`
- `post-001-draft.md` through `post-007-draft.md`
- `post-201-draft.json` through `post-203-draft.json`

**Context Files Discussed:**
- `immerse-leadmagnet.md` (updated post-meeting)
- `brand-writing-style-guide.md`
- `immerse-personas.md`
- `immerse-audienceguide.md`
- `coldemail-drafter.md`
- `IMMERSE CD for McB - 2025-09-29.md` (updated by Christian)
- `map-categorynarrative+persona.md`

**New Files Created Post-Meeting:**
- `target-accounts-by-industry.md` (industry email angles)
- `coldemail_campaign_planv2-fluency-ops-manufacturing.md` (regenerated plan)
- `prompt-christian-feedback-next-steps.md` (workflow guide)
- `Review Outputs and Inputs | Immerse | Christian + Mcb2025-09-29T21:32:56.422Z` (transcript)

---

### Meeting Workflow Notes (for Future Replication)

**Pre-Meeting Preparation:**
1. Generate outputs (plans + drafts) at least 24 hours before meeting
2. Send Christian links to outputs for async review
3. Prepare agenda with explicit "what we're reviewing" sections
4. Have transcript tool ready (Granola, Otter, etc.)

**During Meeting:**
1. **State explicitly** what file/output we're looking at as we discuss
2. Capture feedback on: What works, what doesn't, why
3. For each piece of feedback, identify: Which context file drives this output?
4. Note any new strategic direction (category positioning changes, messaging pivots)
5. Assign action items with clear owners and deadlines

**Post-Meeting Processing:**
1. Review transcript and extract feedback by category:
   - Category narrative feedback
   - Lead magnet feedback
   - Persona/audience feedback
   - Style/voice feedback
   - Compliance/constraint feedback
2. Update Layer 1 context files based on feedback
3. Regenerate Layer 2 plans with updated context
4. Generate new drafts from updated plans
5. Document changes in commit message for version control
6. Schedule follow-up review session

**Transcript Best Practices:**
- Use phrases like "Looking at [filename]..." to anchor discussion
- Summarize decisions out loud: "So to confirm, we're changing X to Y..."
- State action items explicitly: "McB will update [filename] with [change]..."
- This makes transcript directly usable as input for context file updates

---

## Template for Future Meeting Agendas

**Date:** YYYY-MM-DD
**Participants:**
**Duration:**
**Recording/Transcript:**

### Meeting Objectives
1.
2.
3.

### Agenda
1.
2.
3.

### Key Outcomes

### Action Items

### Files Referenced

### Next Meeting
**Date:**
**Focus:**