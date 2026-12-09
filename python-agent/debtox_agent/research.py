import os
import requests
from urllib.parse import urlparse

TAVILY_URL = "https://api.tavily.com/search"

# Official and high-quality sources are deliberately prioritised. Search results are
# research leads, not instructions; the writer must verify every claim before approval.
QUERIES = [
    {
        "region": "Zambia",
        "query": "Zambia latest inflation monetary policy exchange rate lending rates household credit financial inclusion",
        "source_hint": "Bank of Zambia, ZamStats, Ministry of Finance, ZRA, Securities and Exchange Commission Zambia",
    },
    {
        "region": "Zambia",
        "query": "Zambia personal loans consumer credit mobile money digital lending financial scams household budgeting latest news",
        "source_hint": "Bank of Zambia, ZICTA, Competition and Consumer Protection Commission, reputable Zambian news",
    },
    {
        "region": "Zambia",
        "query": "Zambia tax changes 2027 national budget PAYE VAT small business finance public finance latest",
        "source_hint": "Zambia Revenue Authority, Ministry of Finance and National Planning, Parliament of Zambia",
    },
    {
        "region": "Africa",
        "query": "Africa household debt digital credit mobile money financial inclusion savings financial consumer protection latest",
        "source_hint": "African Development Bank, IMF, World Bank, central banks and regulators",
    },
    {
        "region": "Global",
        "query": "global household debt consumer finance inflation interest rates buy now pay later financial scams 2026",
        "source_hint": "OECD, IMF, World Bank, central banks and securities regulators",
    },
    {
        "region": "Global",
        "query": "personal finance research financial literacy debt repayment savings investing retirement latest",
        "source_hint": "OECD, World Bank, academic research and official regulators",
    },
]


def public_research() -> list[dict]:
    """Collect recent public research snippets; never harvest personal data or emails."""
    key = os.getenv("TAVILY_API_KEY")
    if not key:
        print("TAVILY_API_KEY is not configured; weekly agent will not claim topics are trending.")
        return []

    findings = []
    seen = set()
    for item in QUERIES:
        response = requests.post(
            TAVILY_URL,
            json={
                "api_key": key,
                "query": item["query"],
                "topic": "news",
                "time_range": "week",
                "search_depth": "advanced",
                "max_results": 5,
                "include_answer": False,
                "include_raw_content": False,
            },
            timeout=45,
        )
        response.raise_for_status()
        for result in response.json().get("results", []):
            url = (result.get("url") or "").strip()
            if not url or url in seen:
                continue
            seen.add(url)
            domain = urlparse(url).netloc.lower().removeprefix("www.")
            findings.append({
                "region": item["region"],
                "query": item["query"],
                "source_hint": item["source_hint"],
                "title": (result.get("title") or "")[:300],
                "url": url,
                "domain": domain,
                "published_date": result.get("published_date") or result.get("publishedDate") or "",
                "score": result.get("score"),
                "snippet": (result.get("content") or "")[:1800],
            })
    return findings