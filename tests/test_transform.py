from app.transform import clean_posts, detect_technologies


def story(**kwargs):
    return {"id": 1, "type": "story", "title": "Test", "time": 1700000000, **kwargs}


def test_removes_duplicates_and_invalid_records():
    items = [story(), story(), story(id=2, deleted=True), story(id=3, type="job")]
    assert clean_posts(items)["id"].tolist() == [1]


def test_fills_missing_values():
    row = clean_posts([story()]).iloc[0]
    assert row["score"] == 0
    assert row["author"] == "unknown"


def test_detects_whole_words_only():
    posts = clean_posts([story(title="Python and PostgreSQL in Docker, trust me")])
    found = set(detect_technologies(posts)["technology"])
    assert found == {"Python", "SQL", "Docker"}


def test_empty_input():
    assert detect_technologies(clean_posts([])).empty
