SELECT SUM(amount_cents) AS total_cents
FROM (
  SELECT amount_cents FROM card_payments
  UNION ALL
  SELECT amount_cents FROM cash_payments
) AS all_payments;
