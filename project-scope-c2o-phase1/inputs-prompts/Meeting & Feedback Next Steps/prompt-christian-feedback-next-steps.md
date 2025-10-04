# Meeting Feedback → Context Refinement → Draft Regeneration Workflow

**Purpose:** Process meeting feedback from Christian, update context files systematically, and regenerate campaign outputs (LinkedIn posts & cold emails).

---

## Current State Analysis

### Existing Context Files Structure

**For LinkedIn Posts:**
- `foundational-context/Lead Magnet/immerse-leadmagnet.md` - Calculator/PDF positioning
- `foundational-context/Style Guide/brand-writing-style-guide.md` - Voice & tone rules
- `foundational-context/Audience/immerse-audienceguide.md` - ICP & persona details
- `foundational-context/Templates/linkedin-best-performers-context.md` - Hook patterns, structures
- `foundational-context/Category Narrative/map-categorynarrative+persona.md` - Category design framework

**For Cold Emails:**
- (Confirm what files exist)

**Campaign Plans:**
- `Campaign Plans & Drafts/Linked In Plan & Drafts/immerse_linkedin_campaign_planv1.md`
- `Campaign Plans & Drafts/Linked In Plan & Drafts/immerse_linkedin_campaign_planv2.md`

---

## Phase 1: Pre-Meeting Preparation

### Pre-Meeting Checklist

Before meeting with Christian:
- [ ] Transcript tool is ready (Otter, Fireflies, etc.)
- [ ] Latest versions of all context files are committed to git
- [ ] Know which campaign outputs (planv1 vs planv2) we're discussing
- [ ] Have current draft examples ready to reference

### Meeting Intake Template

```markdown
# Meeting Feedback Session - [Date]

## LinkedIn Post Feedback
### What's Working
-

### What Needs Change
-

### Specific Edits Requested
-

## Cold Email Feedback
### What's Working
-

### What Needs Change
-

### Specific Edits Requested
-

## Context File Changes Identified
### Files to Update:
- [ ] File name | Reason | Priority (High/Medium/Low)

## Action Items
- [ ]
```

---

## Phase 2: Post-Meeting Processing

### Step 1: Initial Transcript Analysis

**Command to run in Claude Code:**

```
@[transcript-file.md] Analyze this meeting transcript and:

1. Extract all feedback on:
   - LinkedIn post content, structure, hooks, CTAs
   - Cold email content, structure, messaging
   - Voice/tone/brand compliance
   - Positioning, category design, value props
   - Persona understanding and messaging fit

2. For each piece of feedback, identify:
   - Which context file(s) need updating
   - What section of the file needs changing
   - Priority level (Critical / Important / Nice-to-have)

3. Create a change manifest:
   - File path
   - Section to change
   - Current problem (based on feedback)
   - Proposed solution
   - Estimated impact on outputs

DO NOT make any changes yet. Just show me the analysis.
```

**Expected Output:**
- Prioritized list of files to update
- Specific sections within each file
- Clear rationale for each change
- Impact assessment

---

### Step 2: File-by-File Approval Workflow

**Command to run in Claude Code:**

```
Let's update files one by one. Start with [filename].

For each file:
1. Show me the current relevant section
2. Show me your proposed changes (use a clear diff format)
3. Explain how this addresses the feedback
4. Wait for my approval

I'll respond with:
- "approved" = make the change
- "skip" = don't change this one
- "revise: [notes]" = adjust your proposal
```

**Approval Process:**
1. Claude shows current content
2. Claude shows proposed changes (diff view)
3. Claude explains rationale
4. You respond: `approved` / `skip` / `revise: [notes]`
5. Claude executes or moves to next file
6. Repeat for all identified files

---

### Step 3: Regenerate Campaign Drafts

**Command to run in Claude Code:**

```
Now regenerate all drafts using the updated context files:

For LinkedIn (planv1):
- Regenerate posts 001-007
- Save to: Campaign Plans & Drafts/Linked In Plan & Drafts/drafts-from-planv1-REVISED/
- Output both JSON and markdown formats

For LinkedIn (planv2):
- Regenerate posts 201-207
- Save to: Campaign Plans & Drafts/Linked In Plan & Drafts/drafts-from-planv2-REVISED/
- Output both JSON and markdown formats

For Cold Emails:
- [specify structure based on cold email setup]
```

---

## Feedback Type → File Mapping Guide

### Voice/Tone Feedback
**If feedback is:** *"Too salesy"* or *"Not confident enough"* or *"Tone feels off"*

**Update:**
- `foundational-context/Style Guide/brand-writing-style-guide.md`
  - Voice & Tone section
  - Red Flags section
  - Performance-Killing Patterns section

---

### Hook/Structure Feedback
**If feedback is:** *"Hooks don't grab attention"* or *"Posts are too long"* or *"Structure is confusing"*

**Update:**
- `foundational-context/Templates/linkedin-best-performers-context.md`
  - Hook Patterns (ranked) section
  - Structure & Length section
  - Ready-to-Reuse Templates section

---

### Positioning Feedback
**If feedback is:** *"Not clear what makes us different"* or *"Too product-focused"* or *"Category design unclear"*

**Update:**
- `foundational-context/Audience/immerse-audienceguide.md` (ICP, differentiation)
- `foundational-context/Category Narrative/map-categorynarrative+persona.md` (category positioning)

---

### CTA/Lead Magnet Feedback
**If feedback is:** *"CTA is unclear"* or *"Too aggressive"* or *"Calculator positioning needs work"*

**Update:**
- `foundational-context/Lead Magnet/immerse-leadmagnet.md` (calculator positioning, UX flow, HR Admin value prop)
- Campaign plan files (CTA copy, utm tracking)

---

### Persona/Messaging Fit Feedback
**If feedback is:** *"Doesn't speak to HR Admins"* or *"Misses persona pain points"* or *"Wrong level of detail"*

**Update:**
- `foundational-context/Audience/immerse-audienceguide.md` (persona details, pain points, jobs-to-be-done)
- `foundational-context/Category Narrative/map-categorynarrative+persona.md` (persona mapping)

---

## Workflow Options

### Option A: Sequential Approval (RECOMMENDED)

```
1. Claude analyzes transcript
2. Claude shows: "I identified 5 files to update"
3. For File 1:
   - Shows current content
   - Shows proposed changes
   - You approve/reject/revise
4. Repeat for Files 2-5
5. Regenerate all drafts
```

**Why this works:**
- You maintain tight control over each change
- Easy to course-correct mid-process
- Less overwhelming than reviewing 50+ changes at once
- Can commit incrementally for rollback safety

---

### Option B: Batch Review

```
1. Claude analyzes transcript
2. Claude creates a summary document with ALL proposed changes
3. You review the full change set
4. You approve all / approve subset / request revisions
5. Claude executes approved changes
6. Regenerate drafts
```

**When to use:**
- Changes are minor or low-risk
- You want to see the full picture before approving anything
- You're confident in the analysis quality

---

## Edge Cases to Handle

### 1. Conflicting Feedback
**Example:** "Make it shorter" + "Add more proof points"

**How Claude should handle:**
- Flag the conflict
- Ask for clarification on priority
- Propose a compromise solution

---

### 2. Vague Feedback
**Example:** "It just doesn't feel right"

**How Claude should handle:**
- Ask clarifying questions
- Reference specific examples from drafts
- Propose 2-3 interpretation options

---

### 3. Cascading Changes
**Example:** "Our persona is wrong"

**How Claude should handle:**
- Identify ALL affected files
- Show the cascade of changes
- Prioritize by impact
- Update in dependency order

---

### 4. Out of Scope Feedback
**Example:** "Can you redesign the calculator UI?"

**How Claude should handle:**
- Note this is out of scope for content files
- Suggest where to capture this feedback (backlog, separate doc)
- Continue with in-scope changes

---

## Post-Meeting Checklist

After completing the workflow:
- [ ] All context files updated per feedback
- [ ] New drafts generated in separate folders (with -REVISED suffix)
- [ ] Side-by-side comparison doc created (old vs new)
- [ ] Changes committed to git with clear message referencing meeting date
- [ ] "What Changed" summary doc created for client review (optional)

---

## Workflow Diagram

```
Meeting Transcript
       ↓
[Claude Analysis]
   - Extract feedback
   - Map to files
   - Prioritize
       ↓
[Change Manifest]
   - File 1: brand-writing-style-guide.md
   - File 2: linkedin-best-performers-context.md
   - File 3: immerse-leadmagnet.md
   - etc.
       ↓
[File-by-File Approval Loop]
   For each file:
   1. Show current
   2. Show proposed
   3. Wait for approval
   4. Execute if approved
       ↓
[All Files Updated]
       ↓
[Regenerate Drafts]
   - LinkedIn posts (JSON + MD)
   - Cold emails (JSON + MD)
       ↓
[Review Outputs]
   Compare old vs new drafts
       ↓
[Commit & Document]
```

---

## Quick Reference Commands

### Command 1: Analyze Transcript
```
@[transcript-file.md] Analyze this meeting transcript and create a change manifest. DO NOT make any changes yet.
```

### Command 2: Update Files One-by-One
```
Start with [filename]. Show current → proposed → rationale. Wait for my approval.
```

### Command 3: Regenerate All Drafts
```
Regenerate all LinkedIn posts (planv1 and planv2) using updated context. Save to -REVISED folders.
```

### Command 4: Create Comparison Doc
```
Create a side-by-side comparison showing what changed in each draft (before vs after).
```

### Command 5: Commit Changes
```
Commit all updated context files with message: "Update context files based on Christian feedback - [date]"
```

---

## Notes & Customizations

(Use this space to add project-specific notes, adjust priorities, or track recurring feedback themes)

---

**Last Updated:** [Date]
**Owner:** McB
**Status:** Ready for next meeting with Christian