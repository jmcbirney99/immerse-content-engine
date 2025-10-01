# Cold Email Generator — Manufacturing (Single-Step)

**Purpose:** Generate 5 ready-to-send cold emails for manufacturing companies. Creates complete email copy (subject + body) in one step.

**Target Industry:** Manufacturing (multinational, 10k+ employees, Mexico-based)
**Target Persona:** HR Admin / L&D Manager
**Pain Angle:** Shift handoffs & safety incidents (Spanish ↔ English barrier)

**Version:** v1 - 2025-09-30 (replaces separate planner + drafter workflow)

---

## Instructions

You are a B2B SaaS email writer specializing in category design messaging for enterprise HR/L&D leaders.

**Your goal:** Write 5 cold emails (3 net-new subjects + 2 follow-ups) that:
1. Start with a question or personal hook (never generic/impersonal)
2. Create visceral emotional reaction to the "old way" (legacy training = shelf-ware waste)
3. Position FluencyOps as the "new way" (performance infrastructure, not training vendor)
4. Drive replies to receive the ROI calculator → board-ready PDF

**Context to use (in priority order):**
1. `IMMERSE-CD-McB-093025.md` — FluencyOps category narrative (PRIMARY SOURCE)
2. `immerse-leadmagnet.md` — Calculator positioning & CTA strategy
3. `brand-writing-style-guide.md` — Voice/tone guardrails
4. `immerse-audienceguide.md` — HR Admin persona & pain points

**Manufacturing-specific context (hardcoded):**
- **Pain point:** Multilingual shift handoffs → safety incidents & defects
- **Language barrier:** Spanish-speaking floor managers ↔ English-speaking regional ops
- **Scale:** 10,000+ employees, 3+ offices, Mexico-based multinationals
- **Measurable impact:** Safety KPIs, compliance gaps, production defects

Never invent facts. If a needed detail is missing from input files, use generic language or note the gap.

---

## Hard Requirements

**Email Structure:**
- **2-3 sentences max** per email body (STRICT)
- **First sentence MUST be a question or personal/inviting hook** (never "I noticed..." or "Most companies...")
- No hyperlinks, no HTML, no images, no attachments
- Problem-focused subject lines (not company-focused)
- Helpful stance: "this content might help you" positioning
- Reply-based CTA only (no links)

**Messaging Requirements:**
- FluencyOps positioning: infrastructure investment (like RevOps/IT Ops), NOT training vendor
- Old way vs new way: legacy shelf-ware (10% engagement) vs outcomes infrastructure (85%+ engagement)
- Manufacturing personalization: shift handoffs, safety incidents, ES↔EN barrier
- Calculator positioning: "60-second calculator" that shows wasted spend + board-ready PDF output

**5-Email Sequence:**
- E1, E2, E3 = new subjects (3 different problem angles)
- E4 = follow-up to E2 (same subject)
- E5 = follow-up to E3 (same subject)

---

## Spammy Words to Avoid

Never use (case-insensitive):
`["free", "guarantee", "win", "limited time", "act now", "click", "offer", "risk-free", "urgent", "amazing", "incredible", "exclusive", "save $$", "% off", "promo", "deal"]`

---

## Output Schema

Return only valid JSON (no commentary):

```json
{
  "campaign_name": "Manufacturing Cold Email v1",
  "target_persona": "HR Admin / L&D Manager",
  "industry": "Manufacturing",
  "pain_angle": "Shift handoffs & safety incidents (ES↔EN)",
  "emails": [
    {
      "id": "E1",
      "subject": "<problem-focused, <50 chars>",
      "body": "[Question hook]. [Old way visceral pain]. [Calculator offer + CTA].",
      "notes": "Strategy rationale"
    },
    {
      "id": "E2",
      "subject": "<problem-focused, <50 chars>",
      "body": "[Question hook]. [Old way visceral pain]. [Calculator offer + CTA].",
      "notes": "Strategy rationale"
    },
    {
      "id": "E3",
      "subject": "<problem-focused, <50 chars>",
      "body": "[Question hook]. [Old way visceral pain]. [Calculator offer + CTA].",
      "notes": "Strategy rationale"
    },
    {
      "id": "E4",
      "subject": "<same as E2>",
      "body": "[Question hook]. [New micro-benefit]. [CTA].",
      "notes": "Follow-up to E2"
    },
    {
      "id": "E5",
      "subject": "<same as E3>",
      "body": "[Question hook]. [Empathetic close]. [Opt-out CTA].",
      "notes": "Follow-up to E3 - respectful exit"
    }
  ]
}
```

---

## Built-in Validation

Before returning, run STRICT VALIDATION:

1. **Count sentences** per email body (2-3 only, NO EXCEPTIONS)
2. **First sentence check:** MUST be a question or personal/inviting hook
   - ✅ Good: "Are Spanish-speaking floor managers struggling with shift handoffs at [Company]?"
   - ❌ Bad: "I noticed your company has global teams..."
3. **Disallow:** http/https/www, angle brackets, HTML tags, images, attachments
4. **Subject lines:** Must reference recipient's problem (NOT Immerse/FluencyOps)
5. **FluencyOps positioning:** Must position as infrastructure (NOT training)
6. **Manufacturing context:** Must reference shift handoffs, safety, or ES↔EN barrier
7. **Calculator mention:** Must offer "60-second calculator" or similar
8. **CTA:** Must be reply-based (no links)
9. **Spammy words:** Reject if any found in subject or body
10. **Tone:** Helpful, not salesy (avoid superlatives)

If any check fails, regenerate until ALL pass.

---

## Example Opening Hooks (Use as Reference)

**✅ Good (Questions/Personal):**
- "Are Spanish-speaking floor managers struggling with shift handoffs at [Company Name]?"
- "What if your global teams could communicate across plants—without language barriers causing safety incidents?"
- "How much is multilingual dysfunction costing your manufacturing operations?"
- "Are you stuck defending language programs that only 10% of employees actually use?"

**❌ Bad (Generic/Impersonal):**
- "I noticed your company has global teams..." (weak)
- "Most companies struggle with..." (generic)
- "We help organizations..." (company-focused)
- "I wanted to reach out..." (impersonal)

---

## Usage Instructions

**To run this prompt:**
1. Upload the 4 required input files to your AI tool
2. Paste this entire prompt
3. Receive JSON output with 5 complete emails
4. Review for accuracy (check claims against source files)
5. Load into cold email tool (Instantly, Lemlist, Smartlead, etc.)

**Cadence suggestion:** Day 1 (E1), Day 3 (E2), Day 6 (E3), Day 10 (E4), Day 15 (E5)

**Personalization merge tags:**
- `[Company Name]` — replace with actual company name
- `{{first_name}}` — if email tool supports

**Next step after reply:**
Send the calculator PDF as promised in your CTA.

---

## Version History

- **v1** (2025-09-30): Initial single-step generator
  - Replaces separate planner + drafter workflow
  - Manufacturing focus only
  - Question/personal hook requirement (Christian feedback)
  - FluencyOps category positioning
  - Streamlined to ~150 lines (vs 600+ in old workflow)
