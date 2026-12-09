# DEBTOX Python Growth Agent

This is a weekly AI-assisted content and research agent for DEBTOX. It creates draft assets in the Base44 Growth Intelligence dashboard; it does **not** publish blog posts, send emails, buy advertising, scrape personal data or contact people automatically.

## What it does

1. Optionally gathers public search snippets through Tavily.
2. Uses either OpenAI (ChatGPT models) or Anthropic (Claude models) to prepare:
   - one SEO-focused author-blog draft;
   - one weekly lead magnet;
   - five platform-specific social posts;
   - three opt-in email nurture drafts;
   - competitor observations with source links where available.
3. Saves drafts to Base44 `ContentAsset` and public competitor observations to `CompetitorInsight`.
4. Leaves content in `draft` status for Daniel to review and approve.

## 1. Install locally (Windows)

Open PowerShell in the `python-agent` folder:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
Copy-Item .env.example .env
```

Open `.env` in VS Code. Enter your AI provider key, Base44 app URL, app ID and Base44 API token. Never commit `.env` to GitHub. Keep `.env.example` blank for credentials.

## 2. Choose ChatGPT or Claude

For OpenAI set `AI_PROVIDER=openai` and `OPENAI_API_KEY`. For Claude set `AI_PROVIDER=anthropic` and `ANTHROPIC_API_KEY`. ChatGPT Plus and Claude subscriptions are separate from API usage; API keys and billing are managed by the respective providers. Current model IDs can be changed using `OPENAI_MODEL` or `ANTHROPIC_MODEL`.

Tavily is optional. Without it the agent creates topic ideas but does not claim live competitor research.

## 3. Run a test on your computer

```powershell
python -m debtox_agent.weekly
```

Expected result: draft content records appear under **Growth → Blog & content** and competitor findings under **Growth → Competitor research** in Base44. If Base44 returns an authentication or permission error, check the published app URL, app ID, API token and administrator permissions.

## 4. Deploy with GitHub Actions (recommended)

The repository includes `.github/workflows/debtox-agent-weekly.yml`. After merging this branch into `main`:

1. Open the GitHub repository **Settings → Secrets and variables → Actions**.
2. Create repository secrets:
   - `OPENAI_API_KEY` (or `ANTHROPIC_API_KEY` if you select Claude);
   - `BASE44_API_TOKEN`;
   - optionally `TAVILY_API_KEY`.
3. Add repository variables:
   - `AI_PROVIDER` = `openai` or `anthropic`;
   - `BASE44_APP_URL` = `https://debtox-author-website-cb70c933.base44.app`;
   - `BASE44_APP_ID` = `6b16b2a7e4e03dd7cb70c933`;
   - `OPENAI_MODEL` = `gpt-4o-mini` (if using OpenAI);
   - `ANTHROPIC_MODEL` = `claude-sonnet-5` (if using Claude).
4. Go to **Actions → DEBTOX Weekly Growth Agent → Run workflow** for the first manual test.
5. Confirm the run completes and draft assets appear in Base44.
6. The scheduled job runs every Monday at 04:00 UTC (06:00 Zambia time).

Only configure the API key for the provider selected in `AI_PROVIDER`. Do not put secrets in repository files, screenshots, chat messages or commits.

## 5. Weekly human approval

Review every article for accuracy, citations, local relevance, originality and consistency with the actual DEBTOX book. Publish approved articles on the author website; schedule approved social posts; send emails only to readers who opted in. Do not auto-publish unverified financial claims.

## 6. Measurement

Download dated Orders, Royalties and KENP Read reports from KDP Reports. Create separate Amazon Attribution tags for website, Facebook, LinkedIn, newsletter and partner campaigns where eligible. Enter dated results into the dashboard. The dashboard counts KDP-reported e-book orders as the official sales total and keeps Amazon Attribution purchases separate to prevent double-counting. KENP pages read are a separate readership measure.

## Troubleshooting

- `401/403`: regenerate/check the Base44 API token and confirm it can write to this app.
- `404`: verify the Base44 published app URL and the entity API path.
- `429`: reduce generation frequency or check model-provider quotas.
- JSON parse error: rerun once; the agent stops instead of saving malformed content.
- No live research: configure `TAVILY_API_KEY`; without it, the agent will not report current competitor findings.