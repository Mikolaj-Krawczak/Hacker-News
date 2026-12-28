from pathlib import Path

SCHEMA = Path(__file__).parent.parent / "sql" / "schema.sql"


def save(conn, posts, technologies):
    """Zapis w jednej transakcji; ponowne uruchomienie nie tworzy duplikatów."""
    with conn.transaction(), conn.cursor() as cur:
        cur.execute(SCHEMA.read_text())
        cur.executemany(
            """INSERT INTO posts (id, title, score, author, created_at)
               VALUES (%s, %s, %s, %s, %s)
               ON CONFLICT (id) DO UPDATE
               SET title = EXCLUDED.title, score = EXCLUDED.score""",
            posts.astype(object).values.tolist(),
        )
        # tytuł mógł się zmienić, więc odświeżamy przypisane technologie
        cur.executemany(
            "DELETE FROM post_technologies WHERE post_id = %s",
            [[post_id] for post_id in posts["id"].tolist()],
        )
        cur.executemany(
            "INSERT INTO post_technologies (post_id, technology) VALUES (%s, %s)",
            technologies.astype(object).values.tolist(),
        )
