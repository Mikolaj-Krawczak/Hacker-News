-- Ranking technologii
SELECT t.technology, COUNT(*) AS posts, ROUND(AVG(p.score), 1) AS avg_score
FROM post_technologies t
JOIN posts p ON p.id = t.post_id
GROUP BY t.technology
ORDER BY posts DESC;

-- 3 najpopularniejsze posty dla każdej technologii
WITH ranked AS (
    SELECT t.technology, p.title, p.score,
           ROW_NUMBER() OVER (PARTITION BY t.technology ORDER BY p.score DESC) AS position
    FROM post_technologies t
    JOIN posts p ON p.id = t.post_id
)
SELECT * FROM ranked WHERE position <= 3 ORDER BY technology, position;
