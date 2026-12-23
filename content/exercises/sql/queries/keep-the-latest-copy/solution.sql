WITH ranked AS (
  SELECT
    external_id,
    email,
    ROW_NUMBER() OVER (PARTITION BY external_id ORDER BY updated_at DESC, id DESC) AS rn
  FROM contact_imports
)
SELECT external_id, email
FROM ranked
WHERE rn = 1
ORDER BY external_id;
