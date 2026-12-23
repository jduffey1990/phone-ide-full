SELECT g.name, 1 AS depth
FROM guides g
JOIN guides m ON m.id = g.manager_id
WHERE m.name = 'Omar'
ORDER BY depth, g.name;
