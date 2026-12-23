def big_paid_customers():
    return (
        Customer.objects
        .filter(orders__status="paid")
        .filter(orders__total_cents__gt=10_000)
    )
