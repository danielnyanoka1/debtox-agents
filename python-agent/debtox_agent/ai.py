import json
import os
from typing import Any

def ask_model(prompt: str) -> dict[str, Any]:
    provider = os.getenv("AI_PROVIDER", "openai").lower()
    if provider == "anthropic":
        from anthropic import Anthropic
        client = Anthropic(api_key=os.environ["ANTHROPIC_API_KEY"])
        message = client.messages.create(
            model=os.getenv("ANTHROPIC_MODEL", "claude-sonnet-5"),
            max_tokens=12000,
            system="You are a rigorous financial journalist, plain-language educator and SEO editor. Return valid JSON only.",
            messages=[{"role": "user", "content": prompt}],
        )
        raw = "".join(block.text for block in message.content if getattr(block, "type", "") == "text")
    else:
        from openai import OpenAI
        client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])
        response = client.chat.completions.create(
            model=os.getenv("OPENAI_MODEL", "gpt-4o-mini"),
            temperature=0.4,
            max_tokens=12000,
            response_format={"type": "json_object"},
            messages=[
                {"role": "system", "content": "You are a rigorous financial journalist, plain-language educator and SEO editor. Return valid JSON only."},
                {"role": "user", "content": prompt},
            ],
        )
        raw = response.choices[0].message.content or "{}"
    try:
        return json.loads(raw)
    except json.JSONDecodeError:
        start, end = raw.find("{"), raw.rfind("}")
        if start < 0 or end <= start:
            raise ValueError("The AI response was not valid JSON. No content was saved.")
        return json.loads(raw[start:end + 1])