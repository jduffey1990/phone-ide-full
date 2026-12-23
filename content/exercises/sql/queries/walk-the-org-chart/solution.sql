WITH RECURSIVE team(id, name, depth) AS (
  SELECT g.id, g.name, 1
  FROM guides g
  JOIN guides m ON m.id = g.manager_id
  WHERE m.name = 'Omar'
  UNION ALL
  SELECT g.id, g.name, t.depth + 1
  FROM guides g
  JOIN team t ON g.manager_id = t.id
)
SELECT name, depth
FROM team
ORDER BY depth, name;
