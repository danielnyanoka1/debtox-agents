import os
import requests

def _create(entity_name: str, item: dict) -> dict:
    app_url = os.environ["BASE44_APP_URL"].rstrip("/")
    app_id = os.environ["BASE44_APP_ID"]
    token = os.environ["BASE44_API_TOKEN"]
    url = f"{app_url}/api/apps/{app_id}/entities/{entity_name}"
    headers = {
        "X-App-Id": app_id,
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json",
    }
    response = requests.post(url, headers=headers, json=item, timeout=45)
    response.raise_for_status()
    return response.json()

def save_content(item: dict) -> dict:
    return _create("ContentAsset", item)

def save_competitor(item: dict) -> dict:
    return _create("CompetitorInsight", item)