SELECT t.title
FROM tours t
JOIN tour_tags tt ON tt.tour_id = t.id
JOIN tags g ON g.id = tt.tag_id
WHERE g.name IN ('family', 'outdoor')
GROUP BY t.id, t.title
HAVING COUNT(*) = 2
ORDER BY t.title;
