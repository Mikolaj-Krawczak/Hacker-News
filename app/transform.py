import re

import pandas as pd

PATTERNS = {
    # języki
    "Python": r"\bpython\b",
    "Java": r"\bjava\b",
    "JavaScript": r"\b(javascript|typescript)\b",
    "Rust": r"\brust\b",
    "Go": r"\bgolang\b",
    "C++": r"\bc\+\+",
    # dane
    "SQL": r"\b(sql|postgres|postgresql|sqlite|mysql)\b",
    "NoSQL": r"\b(nosql|mongodb|redis|cassandra)\b",
    "Data Engineering": r"\b(etl|elt|airflow|spark|databricks|snowflake|data pipelines?)\b",
    "Kafka": r"\bkafka\b",
    # chmura i DevOps
    "AWS": r"\baws\b",
    "Azure": r"\bazure\b",
    "GCP": r"\b(gcp|google cloud)\b",
    "Docker": r"\bdocker\b",
    "Kubernetes": r"\b(kubernetes|k8s)\b",
    "Terraform": r"\bterraform\b",
    "Linux": r"\blinux\b",
    "Git": r"\b(git|github|gitlab)\b",
    # pozostałe
    "AI": r"\b(ai|llms?)\b",
    "Security": r"\b(security|vulnerability|malware|ransomware)\b",
    "Web": r"\b(react|vue|angular|node\.?js|django|fastapi)\b",
}

COLUMNS = ["id", "title", "score", "author", "created_at"]


def clean_posts(items):
    valid = [
        i for i in items
        if i.get("type") == "story" and i.get("title")
        and not i.get("deleted") and not i.get("dead")
    ]
    if not valid:
        return pd.DataFrame(columns=COLUMNS)
    df = pd.DataFrame(valid).reindex(columns=["id", "title", "score", "by", "time"])
    df = df.drop_duplicates(subset="id").dropna(subset=["id", "time"])
    df["title"] = df["title"].str.strip()
    df["score"] = df["score"].fillna(0).astype(int)
    df["author"] = df["by"].fillna("unknown")
    df["created_at"] = pd.to_datetime(df["time"], unit="s", utc=True)
    return df[COLUMNS].reset_index(drop=True)


def detect_technologies(df):
    rows = [
        (post_id, name)
        for post_id, title in zip(df["id"], df["title"])
        for name, pattern in PATTERNS.items()
        if re.search(pattern, title, re.IGNORECASE)
    ]
    return pd.DataFrame(rows, columns=["post_id", "technology"])
