import json
import os
import requests

SYSTEM_PROMPT = (
    "You are a rigorous financial journalist, plain-language educator and SEO editor. "
    "Return valid JSON only. Do not invent facts, statistics, interest rates, legal rules, "
    "testimonials, sales figures or competitor results."
)

def _parse_json(raw: str) -> dict:
    try:
        return json.loads(raw)
    except json.JSONDecodeError:
        start, end = raw.find("{"), raw.rfind("}")
        if start < 0 or end <= start:
            raise ValueError("The AI response was not valid JSON. No content was saved.")
        return json.loads(raw[start:end + 1])

def ask_model(prompt: str) -> dict:
    """Generate a structured content pack using Ollama, Anthropic or OpenAI."""
    provider = os.getenv("AI_PROVIDER", "ollama").lower()
    if provider == "ollama":
        base_url = os.getenv("OLLAMA_BASE_URL", "http://127.0.0.1:11434").rstrip("/")
        model = os.getenv("OLLAMA_MODEL", "").strip()
        if not model or "REPLACE_" in model:
            raise RuntimeError("Set OLLAMA_MODEL to an installed model name. Run 'ollama list' first.")
        response = requests.post(
            f"{base_url}/api/chat",
            json={
                "model": model,
                "messages": [
                    {"role": "system", "content": SYSTEM_PROMPT},
                    {"role": "user", "content": prompt},
                ],
                "stream": False,
                "format": "json",
                "options": {"temperature": 0.3},
            },
            timeout=300,
        )
        response.raise_for_status()
        raw = response.json().get("message", {}).get("content", "")
    elif provider == "anthropic":
        from anthropic import Anthropic
        key = os.getenv("ANTHROPIC_API_KEY") or os.getenv("CLAUDEAPIKEY")
        if not key:
            raise RuntimeError("Set ANTHROPIC_API_KEY (or CLAUDEAPIKEY).")
        client = Anthropic(api_key=key)
        message = client.messages.create(
            model=os.getenv("ANTHROPIC_MODEL", "claude-sonnet-5"),
            max_tokens=12000,
            system=SYSTEM_PROMPT,
            messages=[{"role": "user", "content": prompt}],
        )
        raw = "".join(block.text for block in message.content if getattr(block, "type", "") == "text")
    elif provider == "openai":
        from openai import OpenAI
        key = os.getenv("OPENAI_API_KEY")
        if not key:
            raise RuntimeError("Set OPENAI_API_KEY.")
        client = OpenAI(api_key=key)
        response = client.chat.completions.create(
            model=os.getenv("OPENAI_MODEL", "gpt-4o-mini"),
            temperature=0.3,
            response_format={"type": "json_object"},
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": prompt},
            ],
        )
        raw = response.choices[0].message.content or "{}"
    else:
        raise ValueError("AI_PROVIDER must be one of: ollama, anthropic, openai.")
    result = _parse_json(raw)
    if not isinstance(result, dict):
        raise ValueError("The AI response must be a JSON object.")
    return result
