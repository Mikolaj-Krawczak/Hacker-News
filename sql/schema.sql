CREATE TABLE IF NOT EXISTS posts (
    id         BIGINT PRIMARY KEY,
    title      TEXT NOT NULL,
    score      INTEGER NOT NULL CHECK (score >= 0),
    author     TEXT NOT NULL,
    created_at TIMESTAMPTZ NOT NULL
);

CREATE TABLE IF NOT EXISTS post_technologies (
    post_id    BIGINT NOT NULL REFERENCES posts (id) ON DELETE CASCADE,
    technology TEXT NOT NULL,
    PRIMARY KEY (post_id, technology)
);
