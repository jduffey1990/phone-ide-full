SELECT t.title
FROM tours t
JOIN tour_tags tt ON tt.tour_id = t.id
JOIN tags g ON g.id = tt.tag_id
ORDER BY t.title;
