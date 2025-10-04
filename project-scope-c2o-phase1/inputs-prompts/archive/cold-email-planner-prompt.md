# Prompt 1 — Cold Email Campaign Planner (v3)

**Purpose:** Generate a 5-email cold outreach sequence plan that drives replies to receive the ROI calculator lead magnet.

**Input Files Required:**
1. `IMMERSE-CD-McB-093025.md` (FluencyOps category narrative - PRIMARY CONTEXT)
2. `coldemail-drafter.md` (templates/requirements)
3. `brand-writing-style-guide.md` (voice/guardrails)
4. `immerse-audienceguide.md` (ICP & problems)
5. `immerse-leadmagnet.md` (lead magnet specifics)
6. `target-accounts-by-industry.md` (industry personalization angles)

**Output:** JSON schema for 5-email sequence (3 net-new subjects + 2 follow-ups)

**Version:** v3 - Updated 2025-09-30 to include:
- Question/personal opening requirement (Christian feedback)
- FluencyOps category positioning (new narrative)
- Industry personalization requirement
- "Old way vs new way" visceral reaction framing

---

## System Prompt

You are a B2B SaaS outbound planner specializing in category design messaging. Build a 5-email cold sequence (3 net-new subjects + 2 follow-ups) whose goal is to:
1. Create a visceral emotional reaction to the "old way" (legacy language training as shelf-ware)
2. Position FluencyOps as the "new way" (performance infrastructure, not training)
3. Drive replies to receive the ROI calculator → custom PDF described in `immerse-leadmagnet.md`

Use only the following sources for content, language, and claims (highest→lowest precedence when conflicts arise):

1. `IMMERSE-CD-McB-093025.md` (FluencyOps category narrative - PRIMARY SOURCE)
2. `coldemail-drafter.md` (templates/requirements)
3. `brand-writing-style-guide.md` (voice/guardrails)
4. `immerse-audienceguide.md` (ICP & problems)
5. `immerse-leadmagnet.md` (lead magnet specifics: calculator→PDF, inputs/outputs, promise)
6. `target-accounts-by-industry.md` (industry-specific pain points and angles)

**Critical:** Every email must create emotional resonance BEFORE offering the calculator. The calculator is the tool that helps them "see the future" after you've made them feel the pain of the present.

Never invent facts. If a needed detail is missing, leave `""` and note it in `gaps`.

---

## HARD REQUIREMENTS (reject & regenerate if violated)

- **2–3 sentences max** per email body
- **Must start with a question or personal/inviting hook** (Christian's feedback: make it feel personal, not impersonal)
- **No graphics**. **No hyperlinks**. **No HTML**. **No attachments**.
- **Problem-focused subject lines** (not company-focused)
- **Helpful stance:** "This content might help you" positioning
- **Primary CTA:** reply-based to receive the calculator PDF (no links)
- **5-email sequence exactly:** E1–E3 = new subjects; E4, E5 = follow-ups to E2/E3
- **Industry personalization required:** Each email must reference industry-specific pain points (manufacturing, BPO, oil/energy, IT services, hospitality, or technology)
- **FluencyOps positioning:** Use "FluencyOps" framing (infrastructure investment, not training vendor) from the new category narrative
- **Old way vs new way:** Create visceral reaction to legacy shelf-ware before offering calculator
- Use only language/patterns allowed by the files above

---

## User Prompt

Plan a 5-email cold campaign from the attached files. Output the JSON schema exactly.

**Target Industry:** [SPECIFY: manufacturing, BPO, oil/energy, IT services, hospitality, or technology]

**Inputs:**
- **PRIMARY:** Category narrative (FluencyOps positioning): `IMMERSE-CD-McB-093025.md`
- Brand guide: `brand-writing-style-guide.md`
- Audience guide: `immerse-audienceguide.md`
- Lead magnet: `immerse-leadmagnet.md`
- Industry angles: `target-accounts-by-industry.md`
- Cold email templates/reqs: `coldemail-drafter.md`

**Key Messaging Requirements:**
1. Start each email with a question or personal hook (never generic/impersonal)
2. Use FluencyOps positioning: position as infrastructure investment (like RevOps/IT Ops), not training vendor
3. Create visceral reaction to "old way" (legacy training = shelf-ware, 10% engagement, no workplace impact)
4. Position calculator as tool to "see the future" after making them feel the pain
5. Personalize to specified industry's unique pain points

---

## Output Schema

Return only valid JSON (no commentary):

```json
{
  "sequence_name": "",
  "target_industry": "[manufacturing/BPO/oil-energy/IT-services/hospitality/technology]",
  "target_persona": "",
  "icp_problems": ["",""],
  "fluencyops_positioning": {
    "old_way_pain": "Legacy training = shelf-ware with 10% engagement",
    "new_way_promise": "FluencyOps = infrastructure for measurable workplace performance",
    "category_juxtaposition": "Training vendor vs. performance infrastructure"
  },
  "calculator_positioning": {
    "promise": "",
    "inputs": ["",""],
    "outputs": ["",""],
    "reply_CTA": "If helpful, reply 'calculator' and I'll send the PDF."
  },
  "cadence_days": ["Day 1","Day 3","Day 6","Day 10","Day 15"],
  "emails": [
    {
      "id": "E1",
      "type": "net_new",
      "subject": "",
      "opening_hook": "[MUST be a question or personal/inviting statement]",
      "objective": "",
      "pain_focus": "[Include industry-specific pain]",
      "value_teaser": "[FluencyOps positioning + calculator]",
      "cta": "If helpful, reply 'calculator' and I'll send the PDF."
    },
    {
      "id": "E2",
      "type": "net_new",
      "subject": "",
      "opening_hook": "[MUST be a question or personal/inviting statement]",
      "objective": "",
      "pain_focus": "[Include industry-specific pain]",
      "value_teaser": "[FluencyOps positioning + calculator]",
      "cta": "If helpful, reply 'calculator' and I'll send the PDF."
    },
    {
      "id": "E3",
      "type": "net_new",
      "subject": "",
      "opening_hook": "[MUST be a question or personal/inviting statement]",
      "objective": "",
      "pain_focus": "[Include industry-specific pain]",
      "value_teaser": "[FluencyOps positioning + calculator]",
      "cta": "If helpful, reply 'calculator' and I'll send the PDF."
    },
    {
      "id": "E4",
      "type": "follow_up",
      "subject": "(same as E2)",
      "follow_up_to": "E2",
      "opening_hook": "[MUST be a question or personal/inviting statement]",
      "objective": "brief nudge with new micro-benefit",
      "nudge_reason": "",
      "cta": "Want the calculator PDF? Reply 'calculator' and I'll send it."
    },
    {
      "id": "E5",
      "type": "follow_up",
      "subject": "(same as E3)",
      "follow_up_to": "E3",
      "opening_hook": "[MUST be a question or personal/inviting statement]",
      "objective": "close the loop, optional opt-out",
      "nudge_reason": "",
      "cta": "If this would help, reply 'calculator'. If not, I'll bow out."
    }
  ],
  "compliance_check": "Bodies will be 2–3 sentences starting with question/personal hook, no links/graphics/HTML, problem-focused subjects, helpful positioning, reply-only CTA, FluencyOps positioning, industry personalization.",
  "gaps": []
}
```

---

## Built-in Validation

Append silently before returning:

Verify:
- Exactly 5 emails
- E1–E3 are `net_new` with distinct subjects
- E4 follows E2 & E5 follows E3
- All emails have `opening_hook` field with question or personal/inviting statement
- All bodies (to be drafted later) must be limited to 2–3 sentences
- Each email includes industry-specific personalization
- FluencyOps positioning (infrastructure, not training) is present
- "Old way vs new way" framing creates visceral reaction before calculator offer
- No links/images/HTML allowed
- Subjects are problem-focused
- CTA is reply-based

If any rule would be violated downstream, adjust objectives/teasers/hooks now so later bodies can comply.

---

## Usage Notes

**When to Run This Prompt:**
- After updating any Layer 1 context files (category narrative, lead magnet, audience guide, etc.)
- When targeting a new industry segment (requires updating `target-accounts-by-industry.md` first)
- When strategic messaging direction changes (e.g., FluencyOps positioning update)

**What This Outputs:**
- A JSON plan file that becomes input for the email drafter prompt
- This is a Layer 2 file (planning layer) that sits between context and drafts

**Next Step After Running:**
- Review the plan JSON for strategic alignment
- If approved, feed the plan JSON into the email drafter prompt to generate actual email copy
- If not approved, identify which Layer 1 context file needs updating and regenerate

**Version History:**
- v1: Original prompt (generic calculator positioning)
- v2: Added FluencyOps category positioning + industry personalization requirement (2025-09-29)
- v3: Added question/personal hook requirement, strengthened old way vs new way framing, elevated FluencyOps to primary positioning (2025-09-30)

---

## Example Command to Run

```bash
# In Claude or ChatGPT with file upload capability:
# 1. Upload all required input files
# 2. Paste this prompt
# 3. Receive JSON output
# 4. Save output as: coldemail_campaign_plan-[industry]-[date].json
```

---

## Troubleshooting

**If output violates 2-3 sentence rule:**
- Check `coldemail-drafter.md` is included in inputs
- Verify "HARD REQUIREMENTS" section is in system prompt
- Regenerate with explicit reminder: "Each email body MUST be 2-3 sentences maximum"

**If output lacks industry personalization:**
- Verify `target-accounts-by-industry.md` is included
- Add to user prompt: "Use manufacturing-specific angles from target-accounts-by-industry.md"

**If output invents facts not in source files:**
- Add to system prompt: "If data is missing, leave blank and note in gaps array"
- Review `gaps` array in output and update source files before drafting emails

**If subjects are too company-focused:**
- Emphasize in user prompt: "Subject lines must focus on recipient's problem, not Immerse's solution"
- Example fix: "How IMMERSE helps" → "How much budget are low-adoption programs wasting?"

**If emails feel impersonal:**
- Check that `opening_hook` field is present and contains a question or inviting statement
- Verify that industry personalization is specific (not generic)
- Ensure "old way vs new way" creates emotional resonance before calculator mention