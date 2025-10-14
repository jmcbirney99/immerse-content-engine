# /analyze-feedback

Orchestrates the 5-agent feedback analysis workflow to update canonical marketing content files.

## Usage

```
/analyze-feedback [path-to-feedback-source]
```

## What This Command Does

Runs all 5 agents in sequence to analyze feedback and update canonical files:

1. **feedback-extractor** - Extracts insights from feedback source
2. **file-reviewer** - Reviews current state of canonical files
3. **update-proposer** - Proposes specific file updates
4. **update-applier** - Applies approved updates (with user confirmation)
5. **analysis-logger** - Creates dated historical record

## Workflow

### Step 1: Extract Feedback
- Read the provided feedback source (meeting transcript, campaign data, etc.)
- Launch feedback-extractor agent
- Output structured insights (what worked, what didn't, strategic changes, gaps)

### Step 2: Review Files (Parallel)
- Launch file-reviewer agent
- Read ALL canonical files (channel-specific + universal):

**Channel-Specific:**
  - cold-email-templates.md (Cold Email only)
  - linkedin-best-performers-context.md (LinkedIn only)
  - blog-templates.md (Blog only - if applicable)

**Universal (All Channels):**
  - immerse-styleguide.md
  - immerse-audienceguide.md
  - target-accounts-by-industry.md
  - immerse-leadmagnet.md

- Output current state summary with channel classification

### Step 3: Propose Updates
- Launch update-proposer agent
- Compare feedback extraction vs file state
- **Apply channel filtering:** Only propose updates to files matching channel tags
  - Cold-email-specific feedback → only update cold-email-templates.md
  - LinkedIn-specific feedback → only update linkedin-best-performers-context.md
  - Universal feedback → update style guide, audience guide, etc.
- Output prioritized list of proposed edits with before/after diffs

### Step 4: Apply Updates (User Approval Required)
- Present proposed updates to user
- Ask: "Approve all / Approve selectively / Reject"
- If approved: Launch update-applier agent
- Apply changes using Edit tool
- Report success/failure per update

### Step 5: Create Analysis Log
- Launch analysis-logger agent
- Synthesize all outputs from Steps 1-4
- Save dated log to `/tracking/feedback-analysis/analysis-[date]-[source].md`

## Example

```
/analyze-feedback meetings/christian-meeting-2025-10-03.md
```

Analyzes the meeting notes and walks through the full workflow.

## Options

- If no path provided, prompt user for feedback source
- Can also accept pasted content directly

## Output

- Updated canonical files (if approved)
- Analysis log saved to tracking directory
- Summary of what changed and why
