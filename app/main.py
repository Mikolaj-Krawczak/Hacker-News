import logging
import os
import time

import psycopg

from app.db import save
from app.fetch import fetch_stories
from app.transform import clean_posts, detect_technologies


def run():
    posts = clean_posts(fetch_stories())
    technologies = detect_technologies(posts)
    with psycopg.connect(os.environ["DATABASE_URL"]) as conn:
        save(conn, posts, technologies)
    logging.info("Zapisano %s postów, %s wzmianek", len(posts), len(technologies))


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(message)s")
    interval = int(os.getenv("INTERVAL_MINUTES", "30"))
    while True:
        try:
            run()
        except Exception:
            logging.exception("Błąd pipeline'u")
        time.sleep(interval * 60)
