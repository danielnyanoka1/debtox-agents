# OpenClaw commissioning — DEBTOX Author Growth Agent

This is for the OpenClawGateway WSL installation. The WSL instance should be treated separately from any Windows-native OpenClaw installation: the WSL agent list and channels are not automatically shared with Windows.

## 1. Pull the latest repository
    cd ~/debtox-agents
    git pull
    cd ~/debtox-agents/python-agent

If this is a new WSL folder, clone first:
    git clone https://github.com/danielnyanoka1/debtox-agents.git ~/debtox-agents

## 2. Confirm Ollama is available
On Windows PowerShell:
    ollama list

In WSL:
    curl http://127.0.0.1:11434/api/tags

If the WSL request fails, check the Windows host address with:
    grep nameserver /etc/resolv.conf
Then set OLLAMA_BASE_URL in python-agent/.env to that reachable host IP and configure Windows Ollama to accept WSL connections. Do not expose Ollama publicly.

In the OpenClaw WSL terminal:
    openclaw models list
    openclaw models status

If the local Ollama provider/model is not listed, run the OpenClaw onboarding/configuration flow and choose Ollama Local Only. Select an exact installed model tag from ollama list. Do not use the old uninstalled gemma4 name. Current OpenClaw provider documentation describes the Ollama provider and its local endpoint.

## 3. Create the named OpenClaw agent in WSL
The previous WSL status check showed only the main agent, even though a Windows-native configuration had a DEBTOX agent. Create it in WSL as a separate agent:
    openclaw agents add debtox-author-growth-agent --workspace ~/.openclaw/workspace-debtox-author-growth-agent --model ollama/EXACT_MODEL_NAME --non-interactive

Replace EXACT_MODEL_NAME with the exact tag shown by ollama list and confirmed by openclaw models list. If OpenClaw says the model reference is unavailable, stop and correct the provider/model setup first.

## 4. Install the skill in the named workspace
    mkdir -p ~/.openclaw/workspace-debtox-author-growth-agent/skills/debtox-author-growth
    cp ~/debtox-agents/openclaw/skills/debtox-author-growth/SKILL.md ~/.openclaw/workspace-debtox-author-growth-agent/skills/debtox-author-growth/SKILL.md

Check:
    openclaw agents list
    openclaw skills list --agent debtox-author-growth-agent

## 5. Configure Python
    cd ~/debtox-agents/python-agent
    python3 -m venv .venv
    source .venv/bin/activate
    pip install -r requirements.txt
    cp .env.example .env

Edit .env and fill in:
- AI_PROVIDER=ollama
- OLLAMA_BASE_URL=http://127.0.0.1:11434 (or the working WSL-reachable address)
- OLLAMA_MODEL=the exact installed Ollama tag
- BASE44_APP_URL=https://debtox-marketing-operations-centre-c11b6f81.base44.app
- BASE44_APP_ID=6b19456f7aa4a02fc11b6f81
- BASE44_API_TOKEN=a new Base44 API token
- TAVILY_API_KEY=your Tavily API key (optional)

Never commit .env or put secrets in OpenClaw workspace files.

## 6. Run a manual test
    cd ~/debtox-agents/python-agent
    source .venv/bin/activate
    python -m debtox_agent.weekly

Then sign in to the Base44 Marketing Operations Centre and check the AI Editorial Queue. Drafts must appear with status draft. Nothing is published or emailed.

## 7. Schedule the weekly Python run in OpenClaw
The command job runs the Python script using its virtual environment. Create it for Monday at 06:00 Zambia time:
    openclaw automations create "0 6 * * 1" --name "DEBTOX Weekly Author Growth" --tz "Africa/Lusaka" --command "bash /home/openclaw/debtox-agents/python-agent/openclaw/run_weekly.sh" --command-cwd "/home/openclaw/debtox-agents/python-agent"

Check and test:
    openclaw automations list --all
    openclaw automations status
    openclaw automations run JOB_ID --wait
    openclaw automations runs JOB_ID

Replace JOB_ID with the actual ID returned by OpenClaw. The WSL computer, Ollama server and Gateway must be running at 06:00 each Monday. Command-job output and errors are retained in OpenClaw run history; the Python runner also appends to python-agent/logs/debtox-weekly.log.

Telegram was not configured in the WSL OpenClaw profile at the last check. Do not add Telegram delivery flags until WSL reports a healthy Telegram channel. If configured later, add --announce --channel telegram --to YOUR_CHAT_ID to the automation command.

## 8. Commissioning acceptance tests
- openclaw agents list shows debtox-author-growth-agent.
- openclaw models status shows the selected Ollama model is available.
- curl from WSL can reach Ollama.
- Python manual run returns success and creates ContentAsset records in Base44.
- Base44 dashboard displays those records in AI Editorial Queue.
- OpenClaw automation is enabled and a forced test run completes successfully.
- No draft is published, emailed or posted without Daniel's explicit approval.

## Official OpenClaw references
- Agents CLI: https://docs.openclaw.ai/cli/agents
- Ollama provider: https://docs.openclaw.ai/providers/ollama
- Automations / cron: https://docs.openclaw.ai/cli/cron
