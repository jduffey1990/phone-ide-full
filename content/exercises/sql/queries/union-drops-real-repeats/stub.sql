SELECT SUM(amount_cents) AS total_cents
FROM (
  SELECT amount_cents FROM card_payments
) AS all_payments;
