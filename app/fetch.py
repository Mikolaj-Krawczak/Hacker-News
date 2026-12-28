from concurrent.futures import ThreadPoolExecutor

import requests

BASE = "https://hacker-news.firebaseio.com/v0"


def get_json(path):
    response = requests.get(f"{BASE}/{path}.json", timeout=10)
    response.raise_for_status()
    return response.json()


def safe_item(item_id):
    try:
        return get_json(f"item/{item_id}")
    except requests.RequestException:
        return None  # pojedynczy błąd nie zatrzymuje pipeline'u


def fetch_stories(limit=1000):
    ids = []
    for name in ("topstories", "beststories", "newstories"):
        ids += get_json(name)
    ids = list(dict.fromkeys(ids))[:limit]
    with ThreadPoolExecutor(max_workers=10) as pool:
        return [item for item in pool.map(safe_item, ids) if item]
