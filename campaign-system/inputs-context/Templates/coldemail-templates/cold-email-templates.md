# Cold Email Templates - Single Source of Truth

**Version:** 1.0
**Last Updated:** 2025-10-03
**Purpose:** Comprehensive guide for drafting Immerse cold emails with proven templates, hard rules, and brand alignment

---

## Hard Rules (Non-Negotiable)

### Format Requirements
- **2-3 sentences max per email body** (no exceptions)
- **MUST start with question or personal/inviting hook** (never "I noticed..." or "Most companies...")
- **No hyperlinks, HTML, images, or attachments** (plain text only)
- **CTA = Reply-based only** ("Reply 'calculator' for the PDF")

### Content Requirements
- **Problem-focused subject lines** (recipient's pain, not our company)
- **Fluency Intelligence positioning** (infrastructure investment, not training vendor)
- **Old way vs new way visceral reaction** before calculator mention
- **Helpful tone** ("this content might help you" not "we're awesome")

### Spam Avoidance
**NEVER use these words:**
free, guarantee, win, limited time, act now, click, offer, risk-free, urgent, amazing, incredible, exclusive, save $$, % off, promo, deal

**Also avoid in brand voice:**
revolutionary, we think, might (when evidence exists)

---

## Template #1: Cold Prospecting Email (Initial Outreach)

### Use Case
First touch in cold email sequence; goal is to get initial reply/interest

### GONG Template Structure
```
Subject: [PROBLEM-FOCUSED - recipient's pain point]

Hi [FIRST NAME],

[Question hook about their pain]. [Visceral old way pain or compelling benefit]. [Calculator offer with helpful tone].

- [YOUR NAME]
```

### Immerse-Specific Example
```
Subject: Defending language programs with 10% engagement?

Hi {{first_name}},

Are you stuck defending language training that only 10% of employees actually use? Most legacy programs report seats filled, not workplace fluency gained—while cross-border teams waste 20-25% of time in miscommunication. I've built a calculator that shows your true cost per functional outcome vs. cost per seat—reply "calculator" and I'll send the PDF.

- [Your Name]
```

**Variables used:** `{{first_name}}`
**Optional enhancements:** Could add `{{company_name}}` to subject ("Defending {{company_name}}'s language programs...") or `{{industry}}` to body for industry-specific pain points.

### How to Create It (GONG Best Practices)

**Use the power of loss aversion**
Frame your message around what they stand to lose. People are 2x more likely to take action to avoid a loss than pursue a benefit.

**Name a specific benefit**
Focus on ONE main benefit. Prospects respond more positively if their interest area is front and center.

**Use words that sell**
- First-person words: "you," "your" (create connection)
- Picture-painting words: "imagine," "envision" (boost win rates)
- Action words tied to outcomes

**Include an interest CTA**
Asking for interest is 2x more effective than asking for time in cold outreach.

---

## Template #2: Cold Prospecting Follow-Up Email

### Use Case
Follow-up 3-5 days after Email #1 if no response

### GONG Template Structure
```
Subject: [REUSE EMAIL #1 SUBJECT LINE]

Hi [FIRST NAME],

[Nicety opener]. [Brief story: OLD PROCESS → SOLUTION → BIG OUTCOME]. [Interest CTA].

- [YOUR NAME]
```

### Immerse-Specific Example
```
Subject: Defending language programs with 10% engagement?

Hi {{first_name}},

I hope you've been well. A manufacturing client was running legacy language training with ~10% engagement—90% wasted spend. By switching to Fluency Intelligence infrastructure, they hit 86% active use and achieved functional fluency 7-10x faster, directly reducing cross-border coordination delays and manager translation bottlenecks. Would that kind of adoption improvement help your team deliver on this year's global ops initiatives?

- [Your Name]
```

**Variables used:** `{{first_name}}`
**Optional enhancements:** Could add `{{industry}}` to tailor the story ("A {{industry}} client was running...") or `{{company_name}}` to personalize the question ("...help {{company_name}} deliver on this year's initiatives?")

### How to Create It (GONG Best Practices)

**Keep it simple**
Lead with a nicety—it's the ONLY opener that drives up reply rates and meetings booked. All other versions performed worse.

**Be informative**
Provide information that's insightful and useful even if they don't buy from you. Otherwise, you're pitching, not delivering value.

**Tell a story**
Include beginning (their current experience), middle (the change—more than just buying), and end (specific results for them).
**CRITICAL:** Using generic ROI language in cold emails decreases success rates by 15%.

**Include an interest CTA**
Sell the conversation, not the meeting. Avoid yes/no questions.

---

## Template #3: Manufacturing-Specific (Industry Angle)

### Context
Manufacturing MNCs face Spanish ↔ English communication barriers among **white-collar knowledge workers** (operations managers, plant directors, supply chain coordinators) coordinating across global sites. Target HR Admins/L&D Managers managing these knowledge workers, NOT frontline factory floor workers.

### Example
```
Subject: Language gaps stalling your {{industry}} initiatives?

Hi {{first_name}},

When your operations managers can't communicate fluently across Spanish-speaking plants and English-speaking regional teams, cross-functional projects stall. I know how frustrating it is when legacy language programs deliver 10% engagement while coordination delays drain productivity. I built a calculator to show what your budget could deliver with Fluency Intelligence infrastructure instead. Want the PDF?

- [Your Name]
```

**Variables used:** `{{first_name}}`, `{{industry}}`
**Industry-specific adaptations:**
- Manufacturing: "...cross-functional initiatives" / "supply chain coordination delays" / "plant-to-regional communication gaps"
- BPO: "...multilingual support operations" / "customer service delays"
- Technology: "...cross-border product development" / "engineering collaboration gaps"

### ⚠️ AVOID Blue-Collar Framing
**DO NOT use:** "shift handoff errors," "safety incidents," "production teams," "factory floor," "warehouse workers" - these reference frontline workers, not white-collar knowledge workers.

**DO use:** "cross-border supply chain coordination," "plant-to-regional communication gaps," "operations management alignment," "cross-functional project delays," "manager translation bottlenecks" - these reference white-collar managers coordinating across global sites.

---

## Quick Brand Reference

**Tone:** Confident, evidence-driven, encouraging, empathetic (NOT aggressive/condescending/preachy)
**Positioning:** Fluency Intelligence = infrastructure investment (NOT training vendor); Old World (~10% engagement) → New World (85%+ engagement)

**Example approved claims:**
- "Cross-border teams waste 20-25% of time in miscommunication (≈$5-10M per 1,000 employees)"
- "Engagement rises from ~10% (legacy) to 85%+ with IMMERSE"
- "Fluency gains achieved 7-10× faster"

**Full brand voice, positioning & approved claims:** See [brand-writing-style-guide.md](../Style%20Guide/brand-writing-style-guide.md)

---

## Lead Magnet CTA

**Phrase:** "Reply 'calculator' for the PDF" (NO LINKS)
**Full details:** See [immerse-leadmagnet.md](../Lead%20Magnet/immerse-leadmagnet.md)

---

## Personalization Variables (Liquid)

### Required Variables (MUST use in every email)
- `{{first_name}}` - **ALWAYS** use in greeting ("Hi {{first_name}},")

### Recommended Variables (use when available)
- `{{company_name}}` - Use in subject or body for company-specific context
- `{{industry}}` - Use to reference industry-specific pain points and outcomes

### Additional Variables (optional - for advanced personalization)
- `{{title}}` - Use to tailor pain points to role
- `{{location}}` - For geo-specific messaging
- `{{team_size}}` - For scale-specific ROI calculations

### Variable Usage Examples

**{{first_name}} (Required):**
```
Hi {{first_name}},

Are you stuck defending language programs that only 10% of employees actually use?
```

**{{company_name}} (Recommended):**
```
Subject: Defending {{company_name}}'s language programs with 10% engagement?

Body: When {{company_name}}'s operations managers can't communicate fluently across Spanish-speaking plants...
```

**{{industry}} (Recommended):**
```
Manufacturing: "...while cross-border supply chain delays and manager translation bottlenecks silently drain millions"
BPO: "...while multilingual support teams lose 20-25% of productivity to miscommunication"
Technology: "...while cross-border engineering teams waste hours in daily standups"
```

### Campaign Types

**1. Broad Campaigns (5-10 sends per domain)**
Use basic personalization: name, company, industry angle from target-accounts-by-industry.md

**Minimum variables:** `{{first_name}}`, `{{industry}}`

**Example:**
```
Subject: Language gaps stalling your {{industry}} initiatives?

Hi {{first_name}},

When your operations managers can't communicate fluently across global sites, cross-functional projects stall. Legacy programs deliver 10% engagement while {{industry}} delays drain productivity. I built a calculator to show what your budget could deliver with Fluency Intelligence infrastructure instead. Want the PDF?
```

**2. Account-Based Campaigns (20 messages to 1 company)**
Deep personalization with:
- Company-specific financial data (via Weiser tool - future)
- Recent initiatives/news
- Specific context (e.g., "particularly important given your recent [company initiative]")

**Minimum variables:** `{{first_name}}`, `{{company_name}}`, `{{industry}}`

**Example:**
```
Subject: {{company_name}}'s Q4 global expansion and language ROI

Hi {{first_name}},

Given {{company_name}}'s expansion into Latin America this quarter, are you confident your teams can communicate fluently across Spanish-speaking sites? {{industry}} companies lose $12,506 per employee annually to multilingual dysfunction. I built a calculator showing what your current language budget delivers vs. Fluency Intelligence infrastructure—reply "calculator" for the board-ready PDF.
```

### Personalization Guidance
- **MUST include** `{{first_name}}` in every email (validation will fail without it)
- **Test which variables improve reply rates** (track performance by variable usage)
- **Avoid over-personalization** that feels creepy or stalker-ish
- **Use Liquid syntax:** `{{variable_name}}` (double curly braces)
- **Industry-specific messaging:** Reference target-accounts-by-industry.md for industry angles

---

## 5-Email Sequence Structure (from coldemail-drafter.md)

### Email #1: Initial Outreach
- **Subject:** Problem-focused
- **Body:** [Question hook]. [Visceral old way pain]. [Calculator offer].
- **Notes:** Must start with question/personal hook

### Email #2: Follow-Up (3-5 days later)
- **Subject:** Same as E1
- **Body:** [Nicety]. [Customer story: OLD → SOLUTION → OUTCOME]. [Interest CTA].
- **Notes:** Tell a story, avoid generic ROI language

### Email #3: Different Angle (3-5 days later)
- **Subject:** New problem-focused subject
- **Body:** [Question hook]. [Different pain point/benefit]. [Calculator offer].
- **Notes:** Fresh angle, same calculator CTA

### Email #4: Reference Previous Outreach
- **Subject:** Same as E2
- **Body:** [Question hook]. [Reference previous note lightly]. [New angle/benefit]. [CTA].
- **Notes:** No links; keep helpful tone

### Email #5: Opt-Out Offer
- **Subject:** Same as E3
- **Body:** [Question hook]. [Final value statement]. [Opt-out CTA: "Let me know if this isn't relevant and I'll bow out"].
- **Notes:** Respectful exit; maintains relationship

---

## Validation Checklist (Before Sending)

Run this STRICT VALIDATION on every email:

### Format
- [ ] 2-3 sentences max (count them!)
- [ ] **First sentence is question or personal/inviting hook** (NOT "I noticed..." or "Most companies...")
- [ ] No http/https/www/links/HTML/images/attachments
- [ ] Plain text only
- [ ] **{{first_name}} variable included** in greeting (REQUIRED)

### Content
- [ ] Subject line speaks to recipient's problem (not our company)
- [ ] Fluency Intelligence positioning included (infrastructure, not training)
- [ ] Creates "old way vs new way" visceral reaction before calculator
- [ ] Helpful tone ("this content might help you")
- [ ] CTA is reply-based (no links)

### Compliance
- [ ] NO spammy words from banned list
- [ ] NO vague claims (every claim has proof)
- [ ] Uses approved claim phrasing exactly (from brand context)
- [ ] NO hedging when evidence exists (avoid "might," "we think")

### Brand Voice
- [ ] Confident but not aggressive
- [ ] Evidence-driven (includes stats/studies)
- [ ] Empathetic and encouraging
- [ ] NOT condescending or preachy

**If any check fails, regenerate until all pass.**

---

## Examples of GOOD vs BAD Opening Hooks

### ✅ GOOD (Question/Personal/Inviting)
- "Are you stuck defending language programs that only 10% of employees actually use?"
- "What if your global team could speak confidently in meetings—without years of training?"
- "How much is multilingual dysfunction costing your manufacturing operations?"
- "Ever wonder why 90% of your language training budget goes unused?"
- "Curious how other HR leaders are cutting language training waste by 80%?"

### ❌ BAD (Generic/Impersonal/Weak)
- "I noticed your company has global teams..." (impersonal)
- "Most companies struggle with..." (generic)
- "We help organizations..." (company-focused)
- "I wanted to reach out..." (weak)
- "Just checking in..." (no value)
- "Hope you're doing well. I'm reaching out because..." (ineffective nicety in Email #1)

---

**Single Source of Truth for Cold Email Templates**
This file consolidates all cold email template guidance. Use this for drafting, reviewing, and validating all cold email campaigns.
