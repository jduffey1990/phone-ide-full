`bill_total`: sum(decimal.Decimal(price) for price in prices)
`price_tag`: f"{decimal.Decimal(text):.2f}"
`clean_decimal`: decimal.Decimal(str(x))  (Decimal(x) copies the float's binary error)
`tax_due`: decimal.Decimal(price) * decimal.Decimal(percent) / 100
