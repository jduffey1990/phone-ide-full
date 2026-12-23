from django.db.models import OuterRef, Subquery


def customers_with_last_status():
    latest = (
        Order.objects
        .filter(customer=OuterRef("pk"))
        .order_by("-ordered_at", "-id")
        .values("status")[:1]
    )
    return Customer.objects.annotate(last_status=Subquery(latest))
