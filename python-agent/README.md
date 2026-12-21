# DEBTOX Author Growth Agent — beginner deployment guide

The production design uses four parts:
1. GitHub Pages remains the public author website.
2. Base44 Marketing Operations Centre stores leads, weekly KPIs, editorial drafts and competitor observations.
3. Python performs research, content generation and saving draft records.
4. OpenClaw Gateway in WSL schedules the Python agent. Ollama provides the local model, so the weekly run does not depend on Anthropic API credits.

## Live links
Public site: https://danielnyanoka1.github.io/debtox-agents/
Kindle listing: https://www.amazon.com/dp/B0G2CLY3L9
Private Base44 dashboard: https://debtox-marketing-operations-centre-c11b6f81.base44.app
GitHub repository: https://github.com/danielnyanoka1/debtox-agents

## Phase 1 — install the project in WSL
Open the OpenClawGateway WSL terminal as the openclaw user:
    cd ~
    git clone https://github.com/danielnyanoka1/debtox-agents.git
    cd ~/debtox-agents/python-agent
    python3 -m venv .venv
    source .venv/bin/activate
    python -m pip install --upgrade pip
    pip install -r requirements.txt
    cp .env.example .env

If the repository folder already exists, use:
    cd ~/debtox-agents
    git pull

## Phase 2 — verify Ollama and select an installed model
On Windows PowerShell:
    ollama list
    ollama serve

If Ollama reports that the port is already in use, it is probably already running.
In WSL:
    curl http://127.0.0.1:11434/api/tags

If that fails, inspect the Windows host address visible to WSL:
    grep nameserver /etc/resolv.conf
Use that IP as OLLAMA_BASE_URL, for example http://WINDOWS_HOST_IP:11434. Configure Ollama to listen on an address reachable from WSL, but do not expose the API to the public internet.

Use the exact model tag shown by ollama list. Do not guess a model name; the previous gemma4 model-not-found error is avoided by selecting an installed tag.

## Phase 3 — configure private credentials
Edit ~/debtox-agents/python-agent/.env and set:
- AI_PROVIDER=ollama
- OLLAMA_BASE_URL to the working local Ollama address
- OLLAMA_MODEL to the exact installed model tag
- BASE44_APP_URL=https://debtox-marketing-operations-centre-c11b6f81.base44.app
- BASE44_APP_ID=6b19456f7aa4a02fc11b6f81
- BASE44_API_TOKEN to a newly created Base44 API token
- TAVILY_API_KEY to your Tavily key (optional; recommended for current-topic research)

Keep .env private. Never paste API keys into chat, commit .env, or place secrets in an OpenClaw skill. The GitHub Actions Anthropic secret is not a substitute for local Ollama access.

## Phase 4 — test Python before scheduling
From ~/debtox-agents/python-agent with the virtual environment active:
    python -m debtox_agent.weekly

A successful run saves draft assets to Base44. It does not publish blog posts or send emails. Open the Base44 dashboard and inspect the AI Editorial Queue.
If Ollama cannot connect, check the endpoint and model. If Base44 returns 401 or 403, create a fresh API token and verify the exact app ID. If Tavily is unavailable, the agent should use evergreen topics and must not label them as trending.

## Phase 5 — install the OpenClaw skill
Copy the skill into the active OpenClaw workspace:
    mkdir -p ~/.openclaw/workspace/skills/debtox-author-growth
    cp ~/debtox-agents/openclaw/skills/debtox-author-growth/SKILL.md ~/.openclaw/workspace/skills/debtox-author-growth/SKILL.md

The skill defines the DEBTOX mission, content rules, research standards, approval controls and reporting format.

## Phase 6 — schedule the weekly run in OpenClaw
First check that the Gateway is running:
    openclaw status
    openclaw automations list --all

Create a Monday 06:00 Africa/Lusaka automation:
    openclaw automations create "0 6 * * 1" --name "DEBTOX Weekly Author Growth" --tz "Africa/Lusaka" --command "bash /home/openclaw/debtox-agents/python-agent/openclaw/run_weekly.sh" --command-cwd "/home/openclaw/debtox-agents/python-agent" --announce --channel telegram --to "YOUR_TELEGRAM_CHAT_ID"

Replace YOUR_TELEGRAM_CHAT_ID with your own Telegram chat ID. If you do not want a Telegram report, remove the --announce, --channel and --to options.

Confirm and test:
    openclaw automations list --all
    openclaw automations status
    openclaw automations run JOB_ID --wait
    openclaw automations runs JOB_ID

Replace JOB_ID with the ID returned by the list command. The WSL host and Gateway must be running at the scheduled time. This command automation runs the Python workflow and returns its log/report; Ollama performs the model generation.

## Phase 7 — commissioning checklist
- [ ] GitHub Pages public author website still opens.
- [ ] Base44 dashboard opens and Daniel can sign in.
- [ ] Dashboard shows the AI Editorial Queue and Competitor Research panels.
- [ ] .env is configured and excluded from Git.
- [ ] Ollama responds from WSL and the selected model is installed.
- [ ] Python test completes and draft records appear in Base44.
- [ ] OpenClaw skill is copied into the active workspace.
- [ ] Weekly automation is listed, enabled and test-run successfully.
- [ ] Telegram receives the completion report, if enabled.
- [ ] Daniel reviews every draft before publication or sending.

## Performance measurement toward 10,000 monthly Kindle sales/readers
Track these separately every week:
- Paid Kindle e-book orders and royalties (KDP).
- Kindle Unlimited KENP pages read.
- Website sessions, source and medium.
- Amazon outbound clicks from tracked campaign links.
- New email subscribers with consent and source.
- Lead-magnet downloads and landing-page conversion.
- Email delivery, open and click rates.
- Social reach, engagement and referral sessions.
- Advertising spend, attributed orders, cost per click, cost per acquisition and ROAS.

Do not treat Amazon clicks as sales or KENP pages as paid purchases. KDP reports remain the source of truth for paid orders, royalties and KENP. The dashboard currently supports manual weekly metric entry; automatic KDP reporting requires a supported export or attribution data source.

## Funnel and scenario planning
Use this funnel:
1. Search/social content brings a relevant reader to an educational article.
2. The article offers a useful debt worksheet or calculator.
3. The reader opts in with clear consent and receives the requested resource.
4. A short educational email sequence builds trust and makes an honest invitation to read DEBTOX.
5. The reader visits Amazon and may purchase or read through Kindle Unlimited.
6. A later message may invite an honest, voluntary review.

At a hypothetical 3% conversion from Amazon listing click to purchase, 10,000 monthly purchases require about 333,334 qualified listing clicks per month. This is arithmetic for scenario planning, not a forecast. Recalculate using measured conversion data.

## What is and is not automated
Automated: research collection, draft generation, draft storage, weekly scheduling, and reporting.
Human approval required: publishing blog posts, sending emails, posting social content, paid advertising and contacting partners.
Not automated: KDP sales extraction. Amazon does not provide a general public API for an author's KDP sales dashboard; use official KDP reports or permitted exports.
The system cannot guarantee 10,000 sales. It is designed to create a repeatable, measurable acquisition and readership process.
