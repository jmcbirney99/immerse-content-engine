# Repository Cleanup Recommendations

**Created:** 2025-10-29
**Purpose:** Identify files for archival or removal before Christian's testing

---

## Files to Keep (Active System)

### ✅ Core Documentation (Root Level)
- `CLAUDE.md` - Quick reference for all workflows ✅ KEEP
- `TESTING-GUIDE.md` - Comprehensive testing instructions for Christian ✅ KEEP (NEW)
- `WORKFLOW-cold-email-linkedin.md` - Cold email & LinkedIn system docs ✅ KEEP
- `WORKFLOW-feedback-analysis.md` - Feedback analysis system ✅ KEEP
- `WORKFLOW-research-ideas.md` - Research & idea management system ✅ KEEP
- `WORKFLOW-content-vault.md` - Content Vault system ✅ KEEP
- `WORKFLOW-viral-video.md` - Viral video system ✅ KEEP

### ✅ Active Directories
- `.claude/` - All agents and commands ✅ KEEP
- `content-engine/` - Research, ideas, PRDs (Phase 1-3) ✅ KEEP
- `tracking/` - Project tracking, transformation status, Content Vault ✅ KEEP
- `project-scope-c2o-phase1/` - Context files, templates, campaign outputs ✅ KEEP
- `meetings/` - Meeting notes and agendas ✅ KEEP
- `_archive/` - Historical files ✅ KEEP

---

## Files to Archive or Remove

### 🟡 Consider Archiving

#### 1. `immerserepoupdate-plan-v2.md` (Root Level)
**Status:** Historical transformation plan (no longer active reference)
**Recommendation:** Move to `_archive/immerserepoupdate-plan-v2.md`
**Reason:**
- This was the original 8-week transformation plan
- The actual transformation is documented in `tracking/transformation-status.md`
- Useful for historical context but could confuse Christian
- Should be archived, not deleted (shows planning process)

**Action:**
```bash
mv immerserepoupdate-plan-v2.md _archive/
```

---

### ✅ Already Deleted (Git shows "D" status)

These files were deleted in previous work and should be committed:

#### Content Marketing Framework (Entire Directory)
- `content-marketing-framework/` - Old framework replaced by new system
- All subdirectories deleted (900-video-hook-templates, hook-database, etc.)

#### Old System Overview Files (Root Level)
- `Feedback-Analysis-System-Overview.md` - Replaced by `WORKFLOW-feedback-analysis.md`
- `LINKEDIN-SYSTEM-OVERVIEW.md` - Replaced by `WORKFLOW-cold-email-linkedin.md`
- `immerse_growth_engine_audit_insights.md` - Archived context

#### Archive Files (Already Deleted from Active Areas)
- `project-scope-c2o-phase1/inputs-context/Archive/` - Various archive files deleted
- These files are in git history if needed

**Action:** These deletions should be committed in next git commit

---

### ✅ Files That Look Old But Are ACTIVE

These files appear outdated but are **actively referenced by agents** - DO NOT DELETE:

#### `project-scope-c2o-phase1/inputs-prompts/` Directory
**Contains:**
- Cold Email agent overview docs
- LinkedIn agent overview docs
- Meeting & Feedback prompts

**Status:** ✅ ACTIVE - Referenced by 6 agents:
- `coldemail-campaign-planner.md`
- `coldemail-drafter.md`
- `coldemail-editor.md`
- `linkedin-campaign-planner.md`
- `linkedin-drafter.md`
- `linkedin-editor.md`

**Action:** KEEP - These are documentation for existing workflows

---

## Recommended Actions Before Christian Tests

### Immediate (Before Handoff)

1. **Archive the transformation plan:**
   ```bash
   mv immerserepoupdate-plan-v2.md _archive/
   ```

2. **Commit all deletions:**
   ```bash
   git add -A
   git commit -m "Clean up repository: archive old framework and system overview files"
   ```

3. **Verify TESTING-GUIDE.md is in root:**
   ```bash
   ls -la TESTING-GUIDE.md
   ```

---

### Optional (After Christian's Testing)

Consider creating a `docs/` directory for better organization:

```
immerse/
├── docs/
│   ├── TESTING-GUIDE.md
│   ├── WORKFLOW-cold-email-linkedin.md
│   ├── WORKFLOW-feedback-analysis.md
│   ├── WORKFLOW-research-ideas.md
│   ├── WORKFLOW-content-vault.md
│   └── WORKFLOW-viral-video.md
├── CLAUDE.md (keep in root for quick reference)
└── README.md (create if needed)
```

**Reason:** Cleaner root directory, easier navigation

**Not urgent:** Can be done after validation testing

---

## Repository State Summary

### Current File Count (Root Level)
- **Active Docs:** 8 markdown files (CLAUDE.md + TESTING-GUIDE.md + 5 WORKFLOW files + 1 plan)
- **Directories:** 6 active directories (.claude, content-engine, tracking, project-scope-c2o-phase1, meetings, _archive)

### After Cleanup
- **Active Docs:** 7 markdown files (remove plan, keep rest)
- **Directories:** Same 6 directories

### Deleted (To Be Committed)
- 1 entire directory (`content-marketing-framework/`)
- 2 system overview files (replaced by WORKFLOW-* files)
- 1 audit insights file (replaced by transformation-status.md)
- Multiple archive files from project-scope-c2o-phase1

---

## Verification Checklist

Before Christian tests, verify:

- [ ] `TESTING-GUIDE.md` exists in root and is comprehensive
- [ ] `CLAUDE.md` is up to date with all commands
- [ ] All 5 WORKFLOW-* files exist and are current
- [ ] `immerserepoupdate-plan-v2.md` moved to `_archive/`
- [ ] All deletions committed to git
- [ ] `.claude/agents/` contains all active agents
- [ ] `.claude/commands/` contains all active commands
- [ ] `content-engine/` directory structure complete
- [ ] `tracking/transformation-status.md` reflects Phase 3 completion
- [ ] No broken references in agent files

---

## Commands to Run

### Archive transformation plan:
```bash
cd /Users/mcbwork/Documents/Consulting/Immerse/immerse
mv immerserepoupdate-plan-v2.md _archive/
```

### Verify cleanup:
```bash
# Check root markdown files
ls -la *.md

# Verify agents directory
ls -la .claude/agents/ | wc -l  # Should show ~19 agents

# Verify commands directory
ls -la .claude/commands/ | wc -l  # Should show ~15 commands

# Check content engine
ls -la content-engine/
```

### Commit changes:
```bash
git add -A
git status  # Review changes
git commit -m "Phase 3 complete: Archive old docs, add testing guide"
```

---

## Final State for Christian

When Christian opens the repo, he should see:

**Root Level (Clean):**
```
CLAUDE.md              ← Quick reference
TESTING-GUIDE.md       ← Start here for testing
WORKFLOW-*.md          ← 5 system documentation files
_archive/              ← Historical files
.claude/               ← Agents and commands
content-engine/        ← Research, ideas, PRDs
tracking/              ← Project status, Content Vault
project-scope-c2o-phase1/ ← Context files, templates, outputs
meetings/              ← Meeting notes
```

**Clear entry point:** `TESTING-GUIDE.md` with step-by-step instructions

---

## Notes

- Keep transformation plan in archive (shows 8x faster achievement)
- Don't delete inputs-prompts (actively used by agents)
- Content marketing framework fully replaced by new system
- All workflow documentation updated through Phase 3
- System is 80% complete and fully testable

**Status:** Ready for Christian's testing after archiving transformation plan and committing deletions.
