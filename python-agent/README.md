# DEBTOX Weekly Financial Editorial & Growth Agent

This Python agent runs from GitHub Actions and saves editorial drafts into the separate Base44 Marketing Operations Centre. The public author website remains the existing GitHub Pages website:

https://danielnyanoka1.github.io/debtox-agents/

Base44 dashboard:
https://debtox-author-website-cb70c933.base44.app/growth

## Weekly output

The agent researches public financial news and official publications, prioritising Zambia, then Africa and international markets. It creates:

- **Two original financial education blog drafts:** one Zambia-focused and one Africa/global.
- **Feynman teaching structure** in each article: plain-language explanation, analogy, worked example, common misconception, why it matters, action steps and teach-back summary.
- **One lead magnet** such as a checklist, planner or worksheet.
- **Seven social drafts:** 3 Facebook, 2 LinkedIn and 2 WhatsApp.
- **Three opt-in email nurture drafts.**
- **Public competitor-marketing observations** where a real source is identified.

The agent does not publish blog posts, send emails, buy ads, harvest email addresses or contact people automatically. Every article remains a Base44 draft until Daniel reviews the evidence, checks financial claims and approves publication.

## 1. Install locally on Windows

Open PowerShell in the `python-agent` folder:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
Copy-Item .env.example .env
```

Open `.env` in VS Code and add your provider key, Base44 API token and optional Tavily key. Never commit `.env`.

## 2. Choose the AI provider

OpenAI:
- `AI_PROVIDER=openai`
- Add `OPENAI_API_KEY`
- Set `OPENAI_MODEL=gpt-4o-mini`

Claude:
- `AI_PROVIDER=anthropic`
- Add `ANTHROPIC_API_KEY`
- Set `ANTHROPIC_MODEL=claude-sonnet-5`

ChatGPT Plus and Claude subscriptions are separate from API usage and billing.

## 3. Enable current-topic research

Create a Tavily API key and set `TAVILY_API_KEY`. The research script runs weekly news searches covering:

- Zambia: inflation, monetary policy, lending, exchange rates, household credit, mobile money, fraud, tax and public finance.
- Africa: digital credit, mobile money, inclusion, savings and consumer protection.
- Global: debt, interest rates, inflation, buy-now-pay-later, scams, financial literacy, saving and investing.

It stores article titles, publication dates where available, source domains, URLs and snippets. The AI is instructed to prioritise official primary sources and distinguish facts from commentary. Without Tavily, the agent generates evergreen ideas and does not label them as trending.

## 4. Test on your computer

```powershell
python -m debtox_agent.weekly
```

The agent should save two blog drafts, one lead magnet, seven social posts and up to three email drafts in Base44. It will stop instead of saving if it receives fewer than two substantive articles or seven social drafts.

## 5. Deploy with GitHub Actions

The workflow file is `.github/workflows/debtox-agent-weekly.yml`. It supports manual execution and a weekly schedule of Monday at 04:00 UTC (06:00 Zambia time).

In GitHub open **Settings → Secrets and variables → Actions**.

Repository secrets:
- `CLAUDEAPIKEY` (already present in this GitHub repository; the workflow maps it to `ANTHROPIC_API_KEY`) or `ANTHROPIC_API_KEY`
- `BASE44_API_TOKEN` (still needs to be added)
- `TAVILY_API_KEY` (still needs to be added for current-topic research)

Repository variables:
- `AI_PROVIDER` = `anthropic` (already configured for the existing Claude secret)
- `BASE44_APP_URL` = `https://debtox-author-website-cb70c933.base44.app`
- `BASE44_APP_ID` = `6b16b2a7e4e03dd7cb70c933`
- `OPENAI_MODEL` = `gpt-4o-mini` (if OpenAI)
- `ANTHROPIC_MODEL` = `claude-sonnet-5` (if Claude)

After adding the two missing secrets, choose **Actions → DEBTOX Weekly Growth Agent → Run workflow**. Check that the run succeeds and draft records appear in Base44.

## 6. Weekly editorial workflow

1. The Python research module collects public news and official-source leads.
2. The AI ranks topics for relevance, recency and reader usefulness.
3. It writes two Feynman-structured articles and supporting marketing assets.
4. Base44 stores the content as drafts in the Editorial Pipeline.
5. Daniel checks dates, citations, rates, calculations, tax/legal claims and originality.
6. Daniel approves the article and publishes it to the public GitHub Pages Articles section.
7. The published URL and performance data are entered into Base44.
8. KDP Orders, Royalties and KENP reports are imported separately from Amazon Attribution results.

## 7. Important editorial safeguards

- Do not invent statistics, lending rates, policy changes, tax thresholds or legal rules.
- Show the as-at date for all financial rates and figures.
- Distinguish the central bank policy rate from the rates a commercial bank actually charges customers.
- Label hypothetical examples as illustrative.
- Do not present general education as personal financial, legal, tax or investment advice.
- Never fabricate testimonials, reviews, author experiences, sales figures or competitor results.
- Do not copy competitors' text, book titles, distinctive frameworks or paid materials.

## Troubleshooting

- 401/403: check the Base44 token and its app permissions.
- 404: verify the Base44 URL and app ID.
- 429: check provider limits and reduce generation frequency.
- No trend research: check `TAVILY_API_KEY`; without it, articles are evergreen.
- Agent rejects output: inspect the JSON response and rerun; it does not publish incomplete output.