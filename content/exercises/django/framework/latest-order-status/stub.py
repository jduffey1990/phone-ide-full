from django.db.models import OuterRef, Subquery


def customers_with_last_status():
    latest = Order.objects.filter()
    return Customer.objects.annotate(last_status=...)
