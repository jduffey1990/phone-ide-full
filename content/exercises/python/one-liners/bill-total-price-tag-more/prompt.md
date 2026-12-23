`bill_total`: The exact decimal total of the price strings: three of '0.10' is exactly 0.30. An empty list totals 0.

`price_tag`: The amount as text with exactly two decimal places, rounded as an exact decimal: '12.5' -> '12.50', '2.675' -> '2.68'.

`clean_decimal`: The exact decimal that matches how the float prints: 0.1 -> exactly 0.1, not 0.1000000000000000055...

`tax_due`: percent percent of price, exact and unrounded: ('19.99', '8.25') -> exactly 1.649175.
