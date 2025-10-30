# CPO Calculator Cold Email Campaign Plan

## Campaign Overview

This is a 5-email cold outreach sequence designed to drive replies from HR Admins at multinational companies. The goal is to get them to request the **Adoption-Adjusted Cost-per-Outcome (CPO) Calculator**, which generates a board-ready ROI summary showing how language training adoption drives real business outcomes.

## Target Audience

**Primary Persona:** HR Admin (Program Owner)  
**Company Profile:** Multinational employers where language proficiency affects collaboration, customer experience, and retention

**Their Core Problems:**
- Spending hours manually creating ROI reports that executives understand
- Low adoption rates (often ~10%) waste 90% of language training budgets
- Traditional tools report "licenses purchased" instead of "outcomes achieved"
- Constantly chasing learners and justifying spend instead of doing strategic work

## Why This Campaign Works

### 1. **Reframes the Conversation**
Instead of selling a product, we're offering a tool that solves an immediate pain: proving program value to leadership. The calculator shifts the conversation from "cost per seat" to "cost per outcome."

### 2. **Eliminates Reporting Burden**
HR Admins are exhausted from manual reporting. The calculator auto-generates board-ready summaries with executive-friendly language (outcomes, ROI, functional fluency metrics).

### 3. **Surfaces Hidden Waste**
Most programs have engagement rates around 10%. The calculator makes this waste visible and quantifiable, arming HR Admins with evidence when they need to justify switching vendors.

### 4. **Builds Confidence**
By providing peer benchmarks and transparent math, the tool empowers HR Admins to recommend renewals or changes with data-backed confidence.

## Email Sequence Structure

### **Emails 1-3: Net New Subjects** (Days 1, 3, 6)

**E1 - "ROI reports executives actually understand"**
- Focus: Eliminates manual reporting burden
- Hook: Board-ready output in minutes
- Outcome: Stop scrambling for reports

**E2 - "How much budget are low-adoption programs wasting?"**
- Focus: Reveals hidden waste from poor engagement
- Hook: Transparent math showing true cost per engaged learner
- Outcome: Evidence for switching conversations

**E3 - "Prove outcomes, not just seat counts"**
- Focus: Reframes procurement as ROI measurement
- Hook: Maps spend to functional fluency
- Outcome: Confident renewal recommendations

### **Emails 4-5: Follow-Ups** (Days 10, 15)

**E4 - Follow-up to E2**
- New value: Peer benchmarking capability
- Tone: Gentle nudge with added benefit
- Takes only 3 minutes to use

**E5 - Follow-up to E3**
- New value: No more manual data chasing
- Tone: Respectful close-out with opt-out option
- Final chance to engage

## Cadence & Timing

- **Day 1:** E1 (Initial problem hook)
- **Day 3:** E2 (Hidden waste angle)
- **Day 6:** E3 (Outcomes reframe)
- **Day 10:** E4 (Follow-up with new benefit)
- **Day 15:** E5 (Final touch with exit option)

## Compliance & Best Practices

All emails follow strict cold outreach rules:
- **2-3 sentences maximum** per email body
- **No hyperlinks, HTML, graphics, or attachments**
- **Problem-focused subject lines** (not company-centric)
- **Helpful positioning** ("this might help you" tone)
- **Reply-based CTA only** (no links to click)

## Success Metrics to Track

- **Reply rate** per email variant
- **Calculator requests** (positive replies)
- **PDF downloads** (post-reply engagement)
- **Meeting bookings** (from calculator recipients)
- **Qualification rate** (ICP fit among responders)

## What Happens After They Reply

When an HR Admin replies requesting the calculator:
1. Send automated response with PDF attachment
2. PDF includes interactive calculator + instructions
3. Calculator requires work email + company size (light gate)
4. Outputs cost per active learner, cost per fluency, wasted spend estimate
5. Auto-generates board-ready summary they can send to executives
6. Follow-up sequence begins 48 hours after PDF send

## Key Gaps to Address

- Peer benchmark data pool existence not yet confirmed (noted as optional feature)
- Spammy word list from drafting template should be cross-checked in final copy
- Need to validate calculator input defaults match current market data

---

## Technical Specification (JSON)

```json
{
  "sequence_name": "CPO Calculator — HR Admin Outreach",
  "target_persona": "HR Admin (Program Owner)",
  "icp_problems": [
    "Difficulty generating ROI reports that executives understand and trust",
    "Low adoption in language programs wastes budget and makes renewal decisions difficult",
    "Traditional tools report licenses not outcomes, leaving HR to manually prove impact",
    "Time spent chasing learners and justifying spend instead of strategic program work"
  ],
  "calculator_positioning": {
    "promise": "Reframe language training spend from cost-per-seat to cost-per-outcome. Generate a board-ready ROI summary in minutes that shows executives how adoption drives real results.",
    "inputs": [
      "Eligible employees for language training",
      "Annual program cost or cost per seat",
      "Engagement rate (default: 86% Immerse vs 10% legacy)",
      "Completion/fluency attainment rate",
      "Target fluency level (CEFR A2/B1/B2/C1)"
    ],
    "outputs": [
      "Cost per Active Learner (Program Cost ÷ engaged users)",
      "Cost per Functional Fluency (tied to actual outcomes)",
      "Wasted Spend estimate (legacy baseline with low engagement)",
      "Savings or Outcomes Gain from switching at same budget"
    ],
    "reply_CTA": "If helpful, reply 'calculator' and I'll send the PDF."
  },
  "cadence_days": ["Day 1", "Day 3", "Day 6", "Day 10", "Day 15"],
  "emails": [
    {
      "id": "E1",
      "type": "net_new",
      "subject": "ROI reports executives actually understand",
      "objective": "Position calculator as solution to reporting burden; emphasize board-ready output that eliminates manual work",
      "pain_focus": "HR Admins spend too much time manually proving program impact; executives want outcomes not license counts",
      "value_teaser": "Our calculator reframes language spend in terms leadership respects: cost per active learner and cost per fluency. Auto-generates a board-ready summary so you stop scrambling for reports.",
      "cta": "If helpful, reply 'calculator' and I'll send the PDF."
    },
    {
      "id": "E2",
      "type": "net_new",
      "subject": "How much budget are low-adoption programs wasting?",
      "objective": "Highlight hidden waste in legacy programs; show calculator reveals adoption gaps with transparent math",
      "pain_focus": "Traditional programs with ~10% engagement waste 90% of spend; HR struggles to surface this to leadership",
      "value_teaser": "Most language programs report licenses, not outcomes. Our calculator shows the true cost per engaged learner and quantifies wasted spend from low adoption—evidence that arms you for switching conversations.",
      "cta": "If helpful, reply 'calculator' and I'll send the PDF."
    },
    {
      "id": "E3",
      "type": "net_new",
      "subject": "Prove outcomes, not just seat counts",
      "objective": "Reframe procurement mindset; emphasize outcomes-based measurement that supports renewal and executive buy-in",
      "pain_focus": "Budget owners don't buy licenses; they buy results. Hard to justify renewal when you can't tie spend to functional fluency.",
      "value_teaser": "Our calculator shifts the frame from procurement to ROI. It maps program cost directly to measurable outcomes—active learners and functional fluency—so you confidently share progress and recommend renewal.",
      "cta": "If helpful, reply 'calculator' and I'll send the PDF."
    },
    {
      "id": "E4",
      "type": "follow_up",
      "subject": "How much budget are low-adoption programs wasting?",
      "follow_up_to": "E2",
      "objective": "Brief nudge with new micro-benefit: peer benchmarking capability",
      "nudge_reason": "The calculator also benchmarks your outcomes vs. industry peers, giving you context for your exec update. Takes 3 minutes to run your numbers.",
      "cta": "Want the calculator PDF? Reply 'calculator' and I'll send it."
    },
    {
      "id": "E5",
      "type": "follow_up",
      "subject": "Prove outcomes, not just seat counts",
      "follow_up_to": "E3",
      "objective": "Close the loop with optional opt-out; reinforce ease of use and time savings",
      "nudge_reason": "No more manual reporting or chasing participation data. The calculator auto-generates the metrics executives need in a format they trust.",
      "cta": "If this would help, reply 'calculator'. If not, I'll bow out."
    }
  ],
  "compliance_check": "Bodies will be 2–3 sentences, no links/graphics/HTML, problem-focused subjects, helpful positioning, reply-only CTA.",
  "gaps": [
    "Peer benchmark data pool existence not confirmed in source files—noted as 'optional' in leadmagnet doc",
    "Specific spammy word list from coldemail-drafter should be cross-checked in final body drafts"
  ]
}
```