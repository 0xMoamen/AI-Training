# SKILL: Multi-Channel Campaign Velocity Engine

## 1. Purpose & Scope
* **Name:** `marketing-campaign-engine`
* **Purpose:** Takes a 1-page marketing brief and instantly turns it into ready-to-publish copy for Meta Ads, LinkedIn, and Email.
* **Problem Solved:** Saves hours of manual writing, editing, and checking for forbidden buzzwords across different marketing channels.

## 2. Trigger Conditions
* **Activate When:** 
  * The user provides a product brief, campaign note, or announcement.
  * Keywords used: "campaign brief", "make ads", "social copy", "email sequence", "omnichannel copy".
* **Do Not Activate When:** 
  * The user wants a long blog post, full whitepaper, or generic strategy advice.

## 3. Step-by-Step Execution Protocol
1. **Read Brief:** Identify the product name, core message, audience, and main call-to-action (CTA).
2. **Filter Buzzwords:** Automatically delete generic terms like "game-changing," "synergy," or "revolutionary."
3. **Generate Assets:**
   * **Meta Ad:** Short, punchy copy with hook, headline, and button text.
   * **LinkedIn Post:** Professional tone with problem-solution structure and hashtags.
   * **Email Sequence:** 3 short emails (1. Launch, 2. Key Benefits, 3. Final Call to Action).
4. **Format Output:** Structure everything in clear Markdown sections for easy copying.

## 4. Standardized Output Schema

```markdown
# Campaign Package: [Campaign Name]

## 1. Meta Ad
* **Primary Text:** [Short ad copy]
* **Headline:** [Catchy headline]
* **CTA Button:** [e.g., Learn More]

## 2. LinkedIn Post
[Post Hook Line]

[Body copy highlighting the main solution]

[Call to Action & Link]
#Hashtags

## 3. Email Sequence
* **Email 1 (Launch):**
  * **Subject:** [Subject Line]
  * **Body:** [Body Text]
* **Email 2 (Value Focus):**
  * **Subject:** [Subject Line]
  * **Body:** [Body Text]
* **Email 3 (Final Call):**
  * **Subject:** [Subject Line]
  * **Body:** [Body Text]

## 4. Compliance Check
* **Forbidden Buzzwords:** Removed (Clean)
* **Status:** Ready for publication
```