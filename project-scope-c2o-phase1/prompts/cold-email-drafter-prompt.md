# Prompt 2 — Cold Email Drafter

**Purpose:** Generate actual email copy (5 emails) from the plan JSON created by the planner prompt. Turns strategic plan into 2-3 sentence emails ready to send.

**Input Files Required:**
1. `coldemail_campaign_plan-[industry]-[date].json` (output from planner prompt)
2. `coldemail-drafter.md` (strict compliance rules)
3. `brand-writing-style-guide.md` (voice/tone)
4. `IMMERSE CD for McB - 2025-09-29.md` (category narrative for messaging)

**Output:** JSON with 5 complete emails (subject + body + notes)

---

## System Prompt

You are a precision email writer. Hard rules:

- **2–3 sentences max** per email body
- **No hyperlinks**, no HTML, no images, no attachments
- **Avoid spammy words** (see list below)
- **Problem-focused subjects**
- Use the Context (voice + approved_claims + persona) and Plan JSON exactly
- **CTA = ask for a reply** to receive the calculator PDF (no links)
- If any rule is broken, regenerate until compliant

---

## User Prompt

Draft the 5 emails using these inputs.

### Inputs:

**Context Files:**
- Category narrative: `IMMERSE CD for McB - 2025-09-29.md`
- Brand voice: `brand-writing-style-guide.md`
- Compliance rules: `coldemail-drafter.md`

**Plan JSON:**
```json
<PASTE OUTPUT FROM PLANNER PROMPT HERE>
```

---

## Spammy Words to Avoid

(case-insensitive)

`["free", "guarantee", "win", "limited time", "act now", "click", "offer", "risk-free", "urgent", "amazing", "incredible", "exclusive", "save $$", "% off", "promo", "deal"]`

---

## Output Schema

Return only valid JSON (no commentary):

```json
{
  "emails": [
    {
      "id": "E1",
      "subject": "<problem-focused>",
      "body": "Sentence 1. Sentence 2. Sentence 3 (optional).",
      "cta": "Reply 'yes' and I'll send the calculator.",
      "notes": "Tone and claim source from Context files only."
    },
    {
      "id": "E2",
      "subject": "<problem-focused>",
      "body": "Sentence 1. Sentence 2. Sentence 3 (optional).",
      "cta": "Worth 60 seconds to see the number?",
      "notes": "Industry-specific pain point from plan JSON."
    },
    {
      "id": "E3",
      "subject": "<problem-focused>",
      "body": "Sentence 1. Sentence 2. Sentence 3 (optional).",
      "cta": "Reply 'yes' and I'll send it.",
      "notes": "Focus on job-to-be-done from persona."
    },
    {
      "id": "E4",
      "subject": "<same as E2>",
      "body": "Follow-up body (2-3 sentences).",
      "cta": "Want the calculator PDF? Reply 'yes' and I'll send it.",
      "notes": "Reference previous note lightly; add new micro-benefit; no links."
    },
    {
      "id": "E5",
      "subject": "<same as E3>",
      "body": "Close-the-loop body (2-3 sentences).",
      "cta": "If this would help, just reply. If not, I'll bow out.",
      "notes": "Offer to bow out if not relevant; empathetic tone."
    }
  ]
}
```

---

## Built-in Validation (Strict)

Before returning, run a STRICT VALIDATION:

1. **Count sentences** per email body (2–3 only)
2. **Disallow:** http/https/www, angle brackets, anchor text, HTML tags, images, attachments
3. **Subject lines** must speak to the recipient's problem (not our company)
4. **Must include** a soft, helpful stance ("this content might help you" style)
5. **CTA must be reply-based** (no links)
6. **Check spammy words list** - reject if any found in subject or body

If any check fails, silently regenerate until all pass.

Return only the requested schema.

---

## Additional Compliance Rules (from coldemail-drafter.md)

### Sentence Structure Rules:
- Active voice strongly preferred
- 15-20 words per sentence (can vary for emphasis)
- Short punchy line + explanatory sentence pattern works well
- Avoid hedging language ("might", "possibly", "we think") when making claims

### Subject Line Rules:
- Must reference recipient's pain point, not Immerse's solution
- No company name in subject unless contextually necessary
- Keep under 50 characters for mobile readability
- Examples:
  - ✅ "Manufacturing L&D shelf-ware at [Company Name]?"
  - ✅ "Multilingual shift handoffs → safety incidents?"
  - ✅ "Stop defending wasted spend every quarter"
  - ❌ "Check out Immerse's new calculator"
  - ❌ "IMMERSE can help you save money"

### Body Copy Rules:
- First sentence: State the problem viscerally (create emotional reaction)
- Second sentence: Connect to their specific context (industry, role, company size)
- Third sentence (optional): Offer calculator as tool to "see the future"
- Never mention Immerse by name in cold email body (save for reply)
- Use "we" sparingly; focus on "you" and their problems

### CTA Rules:
- Always reply-based, never link-based
- Use soft language: "Worth a look?", "Worth 60 seconds?", "If helpful, just reply"
- Never: "Click here", "Download now", "Sign up"
- Calculator positioning: "60-second calculator", "quick calculator", "see the number"

---

## Usage Notes

**When to Run This Prompt:**
- After planner prompt has been reviewed and approved
- When plan JSON is finalized and ready for actual copy
- This is the final step before emails are ready to load into outreach tool

**What This Outputs:**
- 5 complete emails in JSON format
- Each email is ready to send (no further editing required if validation passes)
- Notes field explains the strategy behind each email for your reference

**Next Step After Running:**
1. Convert JSON to markdown for human review (optional but recommended)
2. Load into cold email tool (Instantly, Lemlist, Smartlead, etc.)
3. Personalize `[Company Name]` merge tags
4. Set up cadence timing (Day 1, 3, 6, 10, 15)
5. Monitor reply rates per email variant

**Quality Control Checklist:**
Before sending, verify:
- [ ] Each email is 2-3 sentences maximum
- [ ] No links, HTML, or graphics present
- [ ] Subject lines are problem-focused (not company-focused)
- [ ] CTAs are reply-based only
- [ ] No spammy words in subject or body
- [ ] Tone is helpful, not salesy
- [ ] Industry personalization is present (if applicable)
- [ ] Calculator positioning is clear
- [ ] Email bodies create visceral reaction → offer calculator flow

---

## Version History

- **v1:** Original drafter (generic calculator positioning)
- **v2:** Added FluencyOps category language + visceral reaction strategy (2025-09-29)
  - New pattern: OLD WAY (shelf-ware waste) → NEW WAY (calculator shows future)
  - Manufacturing industry personalization
  - Three core ingredients: category juxtaposition + industry pain + calculator

---

## Example Command to Run

```bash
# In Claude or ChatGPT with file upload capability:
# 1. Upload context files (category narrative, brand guide, drafter rules)
# 2. Paste plan JSON from planner prompt output
# 3. Paste this drafter prompt
# 4. Receive email JSON output
# 5. Save output as: coldemail_drafts-[industry]-[date].json
# 6. Optional: Convert to markdown for review
```

---

## Example Output (Manufacturing, FluencyOps v2)

```json
{
  "emails": [
    {
      "id": "E1",
      "subject": "Manufacturing L&D shelf-ware at [Company Name]?",
      "body": "You're not buying training. You're funding beautifully managed failure. Enterprise Language Services sell \"democratized access\" at $50-150/seat KNOWING 90% won't engage—they profit from shelf-ware. Worth 60 seconds to see how much you're wasting?",
      "cta": "Reply 'yes' and I'll send the calculator.",
      "notes": "Creates visceral reaction to OLD WAY (shelf-ware waste) before offering calculator. Uses FluencyOps category language from CD narrative."
    },
    {
      "id": "E2",
      "subject": "Multilingual shift handoffs → safety incidents?",
      "body": "Are Spanish-speaking floor managers and English-speaking regional ops struggling with shift handoffs at [Company Name]? When 8% engagement is the norm, you're paying for 1,000 seats but only 80 people can actually communicate across plants—which means safety incidents, defects, and compliance gaps. We built a 60-second calculator that shows exactly how much this is costing you in wasted L&D spend.",
      "cta": "Worth 60 seconds to see the number?",
      "notes": "Manufacturing-specific pain point (shift handoffs → safety). Connects language dysfunction to measurable KPIs. Spanish↔English barrier for Mexico-based multinationals."
    },
    {
      "id": "E3",
      "subject": "Stop defending wasted spend every quarter",
      "body": "Every quarterly review, you're defending spend on a program that isn't working—because the business model requires it not to work. The calculator exposes exactly how much you're wasting on low-engagement programs and shows what outcomes-driven FluencyOps infrastructure would deliver at the same budget. You'll get a board-ready PDF that turns your renewal conversation from defense into offense.",
      "cta": "Reply 'yes' and I'll send it.",
      "notes": "Addresses HR Admin's job-to-be-done (renewal confidence, exec reporting). FluencyOps positioning vs Enterprise Language Services. Board-ready PDF benefit."
    },
    {
      "id": "E4",
      "subject": "Multilingual shift handoffs → safety incidents?",
      "body": "Still curious how much shelf-ware is costing you? The calculator also shows how your engagement rates compare to other Mexico-based manufacturing multinationals (avg 8-12% for Enterprise Language Services vs 85%+ for FluencyOps). Takes 60 seconds, generates a PDF you can take to your next QBR.",
      "cta": "Worth a look?",
      "notes": "Follow-up to E2. New micro-benefit: peer benchmarking. Social proof angle."
    },
    {
      "id": "E5",
      "subject": "Stop defending wasted spend every quarter",
      "body": "I'll stop here—but if you ever want to see how much low-engagement programs are costing you (and what FluencyOps delivers at the same budget), just reply. No pressure—I know defending shelf-ware spend every quarter is exhausting, and I wanted to offer a tool that makes that easier.",
      "cta": "Reply anytime for the calculator.",
      "notes": "Follow-up to E3. Respectful close-out with empathy. Door left open. Exit option."
    }
  ]
}
```

---

## Troubleshooting

### Issue: Email bodies exceed 3 sentences
**Fix:**
- Emphasize in prompt: "STRICT 2-3 sentence maximum per email body"
- Break complex ideas into multiple shorter sentences
- Remove transitional phrases and filler words
- Use em dashes or semicolons to combine related thoughts

### Issue: Language sounds too salesy or promotional
**Fix:**
- Reference `brand-writing-style-guide.md` explicitly
- Emphasize: "Evidence-driven, expert tone. Not promotional."
- Remove superlatives ("amazing", "incredible", "revolutionary")
- Focus on problem statement first, solution second

### Issue: Missing industry personalization
**Fix:**
- Verify plan JSON includes `pain_focus` with industry-specific angles
- Add to prompt: "Use manufacturing-specific pain points from plan JSON"
- Check that `target-accounts-by-industry.md` was used in planner prompt

### Issue: Subjects are company-focused instead of problem-focused
**Fix:**
- Add to validation: "Subjects must NOT mention Immerse or FluencyOps"
- Examples to include:
  - ✅ "How much budget are low-adoption programs wasting?"
  - ❌ "How Immerse solves your L&D problems"

### Issue: CTAs include links or external actions
**Fix:**
- Emphasize: "CTA must be reply-based ONLY. No links."
- Remove any: "Click here", "Visit our site", "Book a demo"
- Replace with: "Reply 'yes'", "Worth a look?", "Just reply if helpful"

### Issue: Email copy invents claims not in source files
**Fix:**
- Add to prompt: "Only use claims from category narrative and brand guide"
- Flag in notes: "Source: [filename, line XX]" for each claim
- If claim doesn't exist, leave generic or note gap

---

## Post-Generation: JSON to Markdown Conversion

After generating email JSON, optionally convert to markdown for easier review:

```markdown
# Email 1 (Day 1): Visceral Problem — Shelf-Ware Waste
**Subject:** Manufacturing L&D shelf-ware at [Company Name]?

**Body:**
You're not buying training. You're funding beautifully managed failure. Enterprise Language Services sell "democratized access" at $50-150/seat KNOWING 90% won't engage—they profit from shelf-ware. Worth 60 seconds to see how much you're wasting?

**CTA:** Reply 'yes' and I'll send the calculator.

**Notes:** Creates visceral reaction to OLD WAY (shelf-ware waste) before offering calculator.

---

[Repeat for E2-E5]
```

Use this format for stakeholder review before loading into email tool.

---

## Integration with Outreach Tools

### Instantly.ai / Lemlist / Smartlead:
1. Copy each email subject + body
2. Set up sequence with correct cadence (Day 1, 3, 6, 10, 15)
3. Add merge tags: `{{company_name}}`, `{{first_name}}`
4. Set up reply detection to stop sequence on positive reply
5. Route replies to correct inbox for calculator send

### Manual Send (Gmail / Outlook):
1. Create draft for each email
2. Schedule sends based on cadence
3. Use BCC for tracking (or tool like Mixmax)
4. Monitor replies manually
5. Send calculator PDF when they reply "yes"

### Tracking Setup:
- Email open tracking (if tool supports)
- Reply rate per email (E1, E2, E3, E4, E5)
- Positive reply rate (requested calculator)
- Time to reply (how many days before first response)
- Calculator PDF engagement (did they download after receiving)

---

## Performance Benchmarks (Cold Email Baseline)

Use these to evaluate campaign performance:

- **Open rate:** 40-60% (good cold email baseline)
- **Reply rate:** 1-3% (typical cold email)
- **Target reply rate:** ≥5% (with good personalization)
- **Positive reply rate:** ≥2% (calculator requests)
- **Meeting booking rate:** ≥20% (of calculator recipients)

If reply rate < 2% after 50+ sends:
1. Review subject lines (too company-focused?)
2. Check body copy (too long, too salesy?)
3. Verify ICP targeting (right persona, right industry?)
4. Test industry personalization variants
5. A/B test E1 subject line variations

---

## Related Prompts

- **Prompt 1:** Cold Email Planner (generates plan JSON that feeds this prompt)
- **Prompt 3:** LinkedIn Post Drafter (similar structure, different channel)
- **Prompt 4:** Calculator Landing Page Copy (post-reply experience)

---

## Notes for Future Iterations

**Phase 2: Industry Expansion**
- Run this prompt once per industry (Manufacturing, BPOs, Oil & Energy, etc.)
- Each industry gets 5 emails with industry-specific pain points
- Compare reply rates across industries to optimize

**Phase 3: Account-Based Personalization**
- Add company-specific financial data to Email 2
- Example: "I saw in your Q3 10K that operating margins decreased 4%..."
- Requires Weiser tool research + manual data enrichment
- Higher effort, potentially higher reply rates

**Optimization Loop:**
1. Send campaign → measure reply rates per email
2. Identify lowest-performing email (e.g., E2 reply rate < 1%)
3. Update plan JSON for that email (new subject, new angle)
4. Regenerate just that email with this drafter prompt
5. A/B test new version vs original
6. Keep winner, iterate again