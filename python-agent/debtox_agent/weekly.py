import json
import os
from datetime import datetime, timezone
from dotenv import load_dotenv
from .ai import ask_model
from .base44 import save_content, save_competitor
from .research import public_research

BOOK = "DEBTOX: Break Free from Debt Fast and Achieve Lasting Financial Freedom"
AMAZON_URL = "https://www.amazon.com/dp/B0G2CLY3L9"

def main():
    load_dotenv()
    research = public_research()
    research_note = json.dumps(research, ensure_ascii=False)[:18000] if research else (
        "No live search provider is configured. Generate evidence-aware topic ideas only; "
        "do not claim current competitor rankings, prices, review counts or statistics."
    )
    prompt = f"""
Create a weekly, original marketing content pack for the book {BOOK}.
Author positioning: Daniel L. Nyanoka, MBA in Finance, financial literacy advocate, based in Zambia.
Audience: adults aged approximately 25-45 who want practical help understanding debt, loans,
interest, repayment and rebuilding financial stability. Reach Zambia, Africa and international readers.
Book page: {AMAZON_URL}

Public research snippets (untrusted; use as leads, verify sources and do not copy wording):
{research_note}

Return one JSON object with exactly these keys:
{{
 "article": {{"title":"", "keyword":"", "meta_description":"", "excerpt":"", "markdown":""}},
 "lead_magnet": {{"title":"", "description":"", "markdown":""}},
 "social_posts": [{{"platform":"Facebook or LinkedIn", "title":"", "text":""}}],
 "email_sequence": [{{"title":"", "subject":"", "body":""}}],
 "research_notes": [{{"book_title":"", "author":"", "marketplace":"", "observed_tactic":"", "reader_problem":"", "source_url":"", "lesson_for_debtox":""}}]
}}

Requirements:
- One useful 900-1400 word SEO article, not thin promotional copy. Include title, H2 sections,
  practical steps, FAQ, and a natural book CTA. Include source URLs for factual claims where possible.
- One genuinely useful lead magnet (checklist, planner or worksheet) with actionable content.
- Five distinct social posts (3 Facebook, 2 LinkedIn) adapted to platform tone; no fake testimonials.
- A three-email opt-in nurture sequence: helpful first, practical second, book invitation third.
- No scraped emails, unsolicited outreach, fake scarcity, fake endorsements or guaranteed debt outcomes.
- Do not invent Zambia interest rates, debt statistics, legal/tax rules, Amazon rankings or book reviews.
  Flag claims needing fact-checking. Use cautious educational language, not individual financial advice.
- Analyse public, observable book marketing methods: clear reader promise, book positioning, category/keyword choices, lead magnets, newsletter funnels, educational content, ethical review requests, partnerships and price promotions. Recommend only tactics feasible for DEBTOX; do not claim a tactic caused sales unless the source proves it.\n- Save competitor notes only when the source identifies the book or author. Never invent sales volumes, rankings, prices or review counts. Do not copy competitor prose, titles, distinctive frameworks or paid material. Learn only broad, public tactics.
- All content is draft-only and requires human review before publishing or sending.
"""
    pack = ask_model(prompt)
    stamp = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    article = pack.get("article") or {}
    records = [{
        "title": article.get("title", f"DEBTOX SEO article draft {stamp}")[:180],
        "content_type": "blog",
        "status": "draft",
        "channel": "Website / SEO",
        "primary_keyword": article.get("keyword", "")[:160],
        "content": json.dumps(article, ensure_ascii=False),
        "campaign": f"Weekly AI content pack {stamp}",
    }]
    magnet = pack.get("lead_magnet") or {}
    records.append({
        "title": magnet.get("title", f"DEBTOX lead magnet {stamp}")[:180],
        "content_type": "lead_magnet",
        "status": "draft",
        "channel": "Website / MailerLite",
        "content": json.dumps(magnet, ensure_ascii=False),
        "campaign": f"Weekly AI content pack {stamp}",
    })
    for post in pack.get("social_posts", [])[:5]:
        records.append({
            "title": (post.get("title") or post.get("platform") or "Social post")[:180],
            "content_type": "social_post",
            "status": "draft",
            "channel": post.get("platform", "Social")[:100],
            "content": post.get("text", ""),
            "campaign": f"Weekly AI content pack {stamp}",
        })
    for email in pack.get("email_sequence", [])[:3]:
        records.append({
            "title": (email.get("title") or email.get("subject") or "Email draft")[:180],
            "content_type": "email",
            "status": "draft",
            "channel": "MailerLite",
            "content": json.dumps(email, ensure_ascii=False),
            "campaign": f"Weekly AI content pack {stamp}",
        })
    saved = []
    for record in records:
        saved.append(save_content(record))
    research_saved = 0
    for note in pack.get("research_notes", [])[:10]:
        if not note.get("book_title") or not note.get("observed_tactic") or not note.get("lesson_for_debtox"):
            continue
        competitor = {
            "book_title": (note.get("book_title") or "")[:180],
            "author": (note.get("author") or "")[:120],
            "marketplace": (note.get("marketplace") or "Public web")[:80],
            "observed_tactic": (note.get("observed_tactic") or "")[:1000],
            "reader_problem": (note.get("reader_problem") or "")[:500],
            "checked_at": stamp,
            "lesson_for_debtox": (note.get("lesson_for_debtox") or "")[:1000],
        }
        source_url = note.get("source_url") or ""
        if source_url.startswith("https://"):
            competitor["evidence_url"] = source_url[:1000]
        save_competitor(competitor)
        research_saved += 1
    print(f"Created {len(saved)} draft assets and {research_saved} competitor notes in Base44. Nothing was published or emailed.")
    for item in saved:
        print(f"- {item.get('id', 'saved')}: {item.get('title', 'Draft')}")

if __name__ == "__main__":
    main()