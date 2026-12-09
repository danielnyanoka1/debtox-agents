import os
import requests

def public_research() -> list[dict]:
    """Fetch public search snippets only; never harvest email addresses or personal data."""
    key = os.getenv("TAVILY_API_KEY")
    if not key:
        return []
    queries = [
        "best books on getting out of debt debt payoff personal finance book",
        "debt repayment methods snowball avalanche reader questions",
        "personal finance book lead magnet email newsletter author marketing",
    ]
    findings = []
    for query in queries:
        response = requests.post(
            "https://api.tavily.com/search",
            json={"api_key": key, "query": query, "search_depth": "basic", "max_results": 5, "include_answer": False},
            timeout=30,
        )
        response.raise_for_status()
        for item in response.json().get("results", []):
            findings.append({
                "title": item.get("title", ""),
                "url": item.get("url", ""),
                "content": (item.get("content", "") or "")[:1200],
                "query": query,
            })
    return findings