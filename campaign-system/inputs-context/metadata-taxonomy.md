# Metadata Taxonomy - Immerse Content Marketing System

**Version:** 1.0
**Last Updated:** 2025-10-29
**Purpose:** Canonical reference for all metadata tags used across research, ideas, Content Vault, and PRD systems

---

## Overview

This document defines the official taxonomy for tagging content, ideas, research outputs, and assets throughout the Immerse content marketing system. Consistent tagging enables:

- Filtering and organizing ideas by persona, industry, channel, or funnel stage
- Tracking field-validated insights from customer interactions
- Generating persona-specific PRDs with relevant context
- Measuring content performance across segments

**Usage:** All agents, workflows, and manual entries MUST use tags from this canonical list. New tags require approval and taxonomy update.

---

## Tag Categories

### 1. Persona Tags

**Format:** `#persona-[name]`

**Canonical personas (from Audience Guide):**

- `#persona-executive-sponsor` — CHRO/VP HR; budget decision maker; focuses on business impact, adoption, retention
- `#persona-hr-admin` — Program owner; implements rollout; needs dashboards, reporting, learner support
- `#persona-ld-manager` — Learning & Development Manager; designs programs; focuses on learner outcomes and content relevance
- `#persona-operations-leader` — Operations/Plant Director; frontline leader; needs functional fluency for cross-border collaboration
- `#persona-it-infosec` — IT/InfoSec stakeholder; ensures security, compliance, integration; focuses on SSO, LMS, data privacy
- `#persona-procurement-finance` — Procurement/Finance stakeholder; evaluates budget, pricing, ROI; focuses on cost predictability
- `#persona-line-manager` — Frontline manager/team lead; influencer; wants minimal disruption, role-relevant content, fast time-to-value
- `#persona-international-employee` — End user/learner; needs safe practice, flexible scheduling, confidence building, workplace relevance

**D2C Consumer Persona (TBD):**
- `#persona-consumer` — End consumer for Instagram/TikTok social content (TO BE DEVELOPED in Phase 2 per Oct 20 strategic priority)

**Usage notes:**
- Use multiple persona tags when content addresses multiple audiences (e.g., `#persona-executive-sponsor #persona-hr-admin`)
- Primary persona should be listed first
- Ghostwriting content for Christian should use `#persona-executive-sponsor` (his target audience)

---

### 2. Industry Tags

**Format:** `#industry-[name]`

**Canonical industries (from Audience Guide and Content Vault):**

- `#industry-manufacturing` — Multinational manufacturers; cross-border plant operations; safety/compliance communication critical
- `#industry-bpo` — Business Process Outsourcing; customer service, call centers; communication quality drives client satisfaction
- `#industry-oil-energy` — Oil & Gas, Energy sector; global operations; technical and safety communication critical
- `#industry-it-services` — IT Services & Consulting; distributed teams; client-facing communication and collaboration
- `#industry-logistics` — Logistics & Supply Chain; cross-border coordination; efficiency and accuracy critical
- `#industry-healthcare` — Healthcare & Pharma; regulatory compliance; patient safety communication
- `#industry-financial-services` — Banking, Insurance, Financial Services; regulatory compliance; client communication critical
- `#industry-hospitality` — Hotels, Tourism, Hospitality; customer-facing; multilingual service quality
- `#industry-technology` — Tech companies (e.g., Fortinet); distributed global teams; product documentation and support
- `#industry-general` — Cross-industry/industry-agnostic content

**Usage notes:**
- Use industry tags to filter insights by sector-specific pain points
- Content Vault entries should tag industry context even if insights are transferable
- Research from competitor content should include industry context of their examples

---

### 3. Funnel Stage Tags

**Format:** `#funnel-[stage]`

**Canonical funnel stages (from Audience Guide):**

- `#funnel-awareness` — Prospect recognizes speaking-confidence gap or Hidden Liabilities problem; seeks education; content: exec POV, problem framing, CTA: 20-min briefing
- `#funnel-consideration` — Prospect compares solutions (trainer-led vs VR/AI); evaluates fit; content: comparison matrix, proof points; CTA: pilot design call
- `#funnel-decision` — Prospect confirms security, ROI, integration; ready to commit; content: case studies, security docs, ROI calc; CTA: 6-week pilot SOW
- `#funnel-adoption` — Customer implements rollout; needs operational support; content: launch playbook, dashboards, comms kit; CTA: EBR cadence setup
- `#funnel-expansion` — Customer evaluates scaling (geographic/role expansion); content: cohort results, role-based content; CTA: expansion proposal

**Usage notes:**
- Multiple funnel tags allowed if content serves multiple stages (e.g., case study works for consideration + decision)
- Content Vault insights should reflect the funnel stage where language/objection appeared
- PRD system will filter canonical files and Content Vault by funnel stage to provide relevant context

---

### 4. Channel Tags

**Format:** `#channel-[type]`

**Canonical channels:**

**B2B Enterprise Channels (existing workflows):**
- `#channel-cold-email` — Cold email sequences; 3-stage workflow (plan → draft → edit); output: 5-email sequences
- `#channel-linkedin-b2b` — LinkedIn B2B posts targeting enterprise buyers; 3-stage workflow; output: posts, articles, executive POVs
- `#channel-linkedin-newsletter` — LinkedIn Newsletter format (STRATEGIC PRIORITY per Oct 20; template TBD)

**Social/D2C Channels (in development):**
- `#channel-instagram` — Instagram posts/stories; D2C consumer-focused; template TBD (Oct 20 strategic gap)
- `#channel-tiktok` — TikTok short-form video; D2C consumer-focused; template TBD (Oct 20 strategic gap)
- `#channel-youtube` — YouTube long-form video (8-12 min); existing `/create-viral-video` workflow; B2B + D2C
- `#channel-youtube-shorts` — YouTube Shorts; short-form video repurposing

**Content/Thought Leadership Channels:**
- `#channel-blog` — Blog posts; long-form thought leadership; SEO-focused
- `#channel-case-study` — Case studies (e.g., Fortinet EBR); evidence-driven; multi-channel use
- `#channel-whitepaper` — Whitepapers, research reports; gated lead magnets

**Distribution Channels:**
- `#channel-newsletter-email` — Email newsletter; subscriber nurture (STRATEGIC PRIORITY per Oct 20 as "forcing function pillar asset")
- `#channel-paid-ads` — Paid advertising (LinkedIn Ads, Google Ads); conversion-focused
- `#channel-webinar` — Webinars, live events; lead generation and education

**Multi-Channel:**
- `#channel-multi` — Content designed for repurposing across multiple channels (e.g., pillar content → email + LinkedIn + blog)

**Usage notes:**
- PRD system currently supports `#channel-cold-email` and `#channel-linkedin-b2b` only (per implementation plan)
- Instagram/TikTok/Newsletter templates will be added iteratively
- Use `#channel-multi` for pillar content that feeds multiple distribution channels
- Content Vault should tag the channel where feedback/insight was observed (e.g., cold email reply, LinkedIn comment)

---

### 5. Content Type Tags

**Format:** `#content-[type]`

**Canonical content types:**

**B2B Enterprise Content:**
- `#content-case-study` — Customer success stories with quantified outcomes (e.g., Fortinet)
- `#content-roi-calculator` — ROI/cost analysis tools; data-driven lead magnets
- `#content-comparison` — Competitive comparison (Immerse vs EF/goFLUENT/etc.)
- `#content-explainer` — How-to, educational content explaining concepts/features
- `#content-thought-leadership` — Executive POV, industry insights, trend analysis
- `#content-problem-solution` — Problem framing + solution narrative (Old World → New World)
- `#content-objection-handling` — Addresses common objections (VR scale, ROI proof, integration)

**Social/Engagement Content:**
- `#content-video-longform` — 8-12 min YouTube video; blueprint-driven production
- `#content-video-shortform` — <60 sec video (Shorts, TikTok, Reels)
- `#content-carousel` — Multi-slide visual posts (LinkedIn, Instagram)
- `#content-infographic` — Data visualization, stat-driven graphics
- `#content-testimonial` — Customer quotes, learner stories (e.g., Katherine Sanchez profile)
- `#content-poll-question` — Engagement-focused interactive content

**Campaign Content:**
- `#content-email-sequence` — 5-email nurture sequence with narrative arc
- `#content-landing-page` — Conversion-focused web page (demo request, pilot signup)
- `#content-sales-enablement` — One-pagers, battle cards, scripts for sales team
- `#content-webinar` — Live or recorded webinar content

**Usage notes:**
- Content type helps filter ideas during curation (e.g., "show me all case study ideas")
- PRD system uses content type to select appropriate templates and success metrics
- Multiple content type tags allowed if piece spans formats (e.g., `#content-case-study #content-video-longform`)

---

### 6. Topic/Theme Tags

**Format:** `#topic-[theme]`

**Canonical topics (from Style Guide and Category Narrative):**

**Core Category Themes (FROTO Framework):**
- `#topic-functional-fluency` — Functional Fluency vs Fake Fluency; real-world application; confidence and capability
- `#topic-hidden-liabilities` — $12,506/employee/year cost; 7.47 hours/week wasted; communication breakdown costs
- `#topic-employee-obsession` — 88%+ engagement vs 10%; learners log in because they want to; 98% apply skills
- `#topic-roi-proof` — 333% ROI; measurable business impact; Kirkpatrick Level 4 outcomes
- `#topic-immersive-ai` — Immersive AI World; 3D environments; hyper-personalized experiences; 7-9× faster fluency

**Pain Point Themes:**
- `#topic-engagement-crisis` — Low adoption (10%); training feels like chore; participation challenges
- `#topic-speaking-anxiety` — Learner fear/anxiety; confidence gaps; meeting participation avoidance
- `#topic-time-to-fluency` — Speed of proficiency; 7-9× faster gains; <3 months vs 18 months traditional
- `#topic-workplace-relevance` — Job-relevant scenarios; real-world application; meetings/calls/presentations
- `#topic-retention-turnover` — Talent retention; 20%+ retention increase; employee satisfaction

**Solution Themes:**
- `#topic-platform-overview` — Fluency Intelligence Platform; 5 integrated components; system architecture
- `#topic-pilot-results` — Pilot outcomes; 6-week pilots; cohort KPIs; Fortinet case study
- `#topic-integration-security` — SSO/LMS integration; GDPR/ISO compliance; InfoSec concerns; PC vs VR
- `#topic-adoption-operations` — Launch playbooks; CSM support; dashboards; reporting
- `#topic-collaboration-gains` — 25%+ collaboration improvement; cross-border teamwork; regional communication

**Competitive Themes:**
- `#topic-vs-traditional` — Immerse vs traditional classroom/trainer-led programs
- `#topic-vs-elearning` — Immerse vs legacy eLearning (Duolingo, Rosetta Stone, etc.)
- `#topic-vs-competitors` — Immerse vs EF Corporate/goFLUENT/Learnship/Learnlight
- `#topic-vr-myths` — Addressing VR misconceptions; PC-first approach; scale concerns

**Industry-Specific Themes:**
- `#topic-manufacturing-communication` — Plant operations; safety communication; cross-border coordination
- `#topic-bpo-customer-service` — Call center quality; customer-facing communication; accent reduction
- `#topic-global-expansion` — M&A integration; new market entry; multilingual teams

**Usage notes:**
- Use 1-3 topic tags per piece (primary + secondary themes)
- Topic tags help organize ideas by strategic theme (e.g., Q4 Hidden Liabilities campaign)
- Content Vault insights should tag topics that resonated with personas

---

### 7. Timing/Urgency Tags

**Format:** `#timing-[type]`

**Canonical timing tags:**

- `#timing-evergreen` — Always relevant; not time-sensitive; can be published anytime
- `#timing-seasonal` — Tied to annual cycle (e.g., Q4 budget planning, January L&D planning, fiscal year-end)
- `#timing-time-sensitive` — Event-driven; requires publication within specific window (product launch, industry news, contract renewal season)
- `#timing-event-tied` — Tied to specific event (conference, webinar, customer meeting, industry announcement)

**Seasonal subcategories (if applicable):**
- `#timing-q4-budget` — Q4 budget planning season (Sept-Dec); CFO approval cycles
- `#timing-q1-planning` — Q1 annual planning (Jan-Feb); new year L&D initiatives
- `#timing-renewal-window` — 60-90 day contract renewal windows; competitive displacement opportunity

**Usage notes:**
- Timing tags help prioritize idea curation (e.g., publish time-sensitive content first)
- Research ideas should include timing assessment based on industry triggers
- PRD system should flag timing constraints for production planning

---

### 8. Source/Credibility Tags

**Format:** `#source-[type]`

**Canonical source tags (for research and ideas):**

**Research Sources:**
- `#source-competitor-analysis` — Extracted from competitor content (EF, goFLUENT, Learnship, etc.)
- `#source-influencer-analysis` — Industry influencer/thought leader content
- `#source-customer-feedback` — Direct customer quotes, survey responses, call insights
- `#source-industry-research` — Third-party research, analyst reports, academic studies

**Credibility Levels:**
- `#source-high-credibility` — Competitor with 10k+ followers; Fortune 500 customer; published research
- `#source-medium-credibility` — Mid-tier competitor; industry blog; customer testimonial
- `#source-low-credibility` — Unverified source; small sample size; anecdotal

**Internal Sources:**
- `#source-human-idea` — Idea submitted by human team member (via `/add-human-idea`)
- `#source-meeting-discussion` — Idea emerged from team meeting, customer call, strategy session
- `#source-content-vault` — Insight validated through Content Vault field testing

**Usage notes:**
- Source tags help filter ideas by reliability during curation
- High-credibility sources prioritized for competitive differentiation
- Content Vault entries should always include source context

---

### 9. Competitive Density Tags

**Format:** `#competition-[level]`

**Canonical competitive density tags:**

- `#competition-high` — Saturated topic; many competitors covering this angle; hard to differentiate
- `#competition-medium` — Moderate coverage; some competitors addressing topic; differentiation possible
- `#competition-low` — Unique angle; few/no competitors covering; high differentiation potential

**Usage notes:**
- Applied during idea organization to assess differentiation opportunity
- Low-competition + high-credibility = high-priority idea
- PRD system should highlight competitive density to guide positioning strategy

---

### 10. Effort/Complexity Tags

**Format:** `#effort-[level]`

**Canonical effort tags:**

- `#effort-low` — 1-2 hours to produce; simple execution; existing templates/data
- `#effort-medium` — 3-5 hours; moderate complexity; some research/coordination needed
- `#effort-high` — 6+ hours; complex production; requires approvals, legal review, custom assets, or multi-stakeholder coordination

**Factors influencing effort:**
- Customer approval required (case study)
- Legal/compliance review needed
- Custom graphics/video production
- Multi-channel asset creation
- Data analysis or research required
- Stakeholder interviews needed

**Usage notes:**
- Used during idea organization to balance sprint capacity
- Helps prioritize quick wins vs strategic bets
- PRD system should estimate effort for production planning

---

### 11. Campaign Tags

**Format:** `#campaign-[name]`

**Active campaigns (examples from current outputs):**

- `#campaign-hidden-liabilities-q4` — Q4 2025 Hidden Liabilities campaign theme
- `#campaign-roi-storytelling` — ROI Calculator and ROI-focused campaign
- `#campaign-manufacturing-q4` — Manufacturing vertical campaign

**Usage notes:**
- Campaign tags group related content for cohesive narrative
- PRD system can filter Content Vault insights by campaign theme
- Add new campaign tags as campaigns launch

---

### 12. Status/Workflow Tags

**Format:** `#status-[state]`

**Canonical status tags (for ideas and PRDs):**

**Idea States:**
- `#status-raw` — Unprocessed idea; needs organization/enrichment
- `#status-organized` — Enriched with metadata; ready for curation
- `#status-curated` — Selected by team for production
- `#status-rejected` — Not selected; archived with rationale
- `#status-parked` — Delayed for later consideration (blockers exist)

**Production States:**
- `#status-prd-draft` — PRD in development
- `#status-prd-approved` — PRD approved; ready for asset creation
- `#status-in-production` — Assets being created
- `#status-in-review` — Assets under review (brand, legal, etc.)
- `#status-published` — Assets published/shipped
- `#status-performance-tracking` — Post-publish; tracking metrics

**Usage notes:**
- Status tags enable workflow visibility and progress tracking
- Idea curator agent should update status after meetings
- PRD system should track production status for project management

---

## Tag Usage Guidelines

### How to Apply Tags

1. **Minimum required tags for all content/ideas:**
   - At least 1 persona tag
   - At least 1 channel tag (for channel-specific content) OR `#channel-multi`
   - At least 1 topic tag
   - At least 1 timing tag

2. **Recommended additional tags:**
   - Funnel stage (if targeting specific buyer journey stage)
   - Industry (if industry-specific)
   - Content type (helps with filtering and organization)
   - Source/credibility (for research-derived ideas)

3. **Research outputs should include:**
   - Source tag (competitor, influencer, industry research)
   - Credibility level tag
   - Competition density tag (for differentiation assessment)

4. **Content Vault entries should include:**
   - Persona, industry, funnel, channel (match to interaction context)
   - Source tag (#source-customer-feedback or #source-content-vault)

5. **Idea management should enrich with:**
   - Effort tag (for sprint planning)
   - Timing tag (for prioritization)
   - Competition tag (for differentiation)
   - Campaign tag (if tied to active campaign)

### Tag Format Standards

- All tags lowercase
- Use hyphens (not underscores or spaces) to separate words
- Prefix format: `#category-value` (e.g., `#persona-hr-admin`, not `#hr-admin`)
- Multiple tags separated by spaces: `#persona-executive-sponsor #industry-manufacturing #funnel-awareness`
- Tags at end of metadata section or start of content block (see examples below)

---

## Example Tag Applications

### Example 1: Research Idea (Competitor Analysis)

```markdown
## Idea: ROI Calculator with Hidden Cost Breakdown

**Description:** Create interactive calculator showing $12,506/employee/year Hidden Liabilities cost with industry-specific breakdowns.

**Tags:** #persona-executive-sponsor #persona-procurement-finance #industry-general #funnel-awareness #funnel-consideration #channel-linkedin-b2b #channel-landing-page #content-roi-calculator #topic-hidden-liabilities #topic-roi-proof #timing-seasonal #timing-q4-budget #source-competitor-analysis #source-high-credibility #competition-medium #effort-high #status-organized
```

### Example 2: Content Vault Entry

```markdown
## Customer Quote: "How do I prove ROI to my CFO?"

**Context:** HR Admin at manufacturing company asked this during discovery call when discussing Q4 budget renewal.

**Insight:** CFOs need hard numbers, not engagement metrics. Language training seen as "nice to have" unless tied to productivity/retention impact.

**Tags:** #persona-hr-admin #persona-procurement-finance #industry-manufacturing #funnel-consideration #channel-cold-email #topic-roi-proof #topic-hidden-liabilities #source-customer-feedback #source-high-credibility
```

### Example 3: Curated Idea (Selected for Sprint)

```markdown
## Idea: Fortinet Case Study Video (Long-form YouTube)

**Decision:** SELECTED
**Priority:** P0 (must ship this sprint)
**Rationale:** Validates enterprise credibility; Fortune Global 100 proof point; low competition on immersive language training case studies.

**Tags:** #persona-executive-sponsor #persona-hr-admin #industry-technology #industry-general #funnel-consideration #funnel-decision #channel-youtube #channel-linkedin-b2b #content-case-study #content-video-longform #topic-pilot-results #topic-roi-proof #topic-employee-obsession #timing-evergreen #source-customer-feedback #source-high-credibility #competition-low #effort-high #campaign-roi-storytelling #status-curated
```

### Example 4: PRD Header Metadata

```markdown
# PRD: FluencyOps ROI Calculator Interactive Tool

**Personas:** Executive Sponsor (CHRO), Procurement/Finance
**Campaign:** Hidden Liabilities Q4
**Channels:** Landing Page, LinkedIn B2B, Email Nurture
**Funnel Stage:** Awareness → Consideration
**Timing:** Time-sensitive (Q4 budget planning)
**Effort:** High (6+ hours; custom calculator build + graphics)

**Tags:** #persona-executive-sponsor #persona-procurement-finance #industry-general #funnel-awareness #funnel-consideration #channel-landing-page #channel-linkedin-b2b #channel-cold-email #content-roi-calculator #topic-hidden-liabilities #topic-roi-proof #timing-seasonal #timing-q4-budget #effort-high #campaign-hidden-liabilities-q4 #status-prd-approved
```

---

## Maintenance & Updates

### Adding New Tags

1. **Proposal:** Document new tag with rationale, category, format, and examples
2. **Review:** Share with team for approval
3. **Update:** Add to this canonical taxonomy document
4. **Communicate:** Notify agents/workflows that reference taxonomy
5. **Backfill:** Consider whether existing content should be re-tagged (optional)

### Deprecating Tags

1. **Document:** Note deprecation date and replacement tag (if applicable)
2. **Migrate:** Update existing content to use new tag
3. **Archive:** Move deprecated tag to "Deprecated Tags" section below
4. **Communicate:** Notify team and update agent prompts

### Version Control

- **Version 1.0 (2025-10-29):** Initial taxonomy based on Audience Guide, Style Guide, and Content Vault structure
- **Future versions:** Update this section with version number, date, and summary of changes

---

## Deprecated Tags

*None yet. Document deprecated tags here with deprecation date and replacement tag.*

---

## Related Documents

- **Audience Guide:** `/project-scope-c2o-phase1/inputs-context/Audience/immerse-audienceguide.md` — Persona details, ICP, pain points
- **Style Guide:** `/project-scope-c2o-phase1/inputs-context/Style Guide/immerse-styleguide.md` — Topic themes, category language (FROTO)
- **Content Vault README:** `/tracking/content-vault/README.md` — Tag usage in Content Vault system
- **Category Narrative:** `/project-scope-c2o-phase1/inputs-context/Category Narrative/immerse-categorynarrative-v3-10032025.md` — Old World → New World framing

---

## Questions or Additions?

If you need to propose a new tag or have questions about taxonomy application, contact the Content Marketing System owner.
