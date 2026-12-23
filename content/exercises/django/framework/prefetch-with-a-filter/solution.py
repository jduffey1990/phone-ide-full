from django.db.models import Prefetch


def tours_with_active_bookings():
    active = Booking.objects.filter(cancelled_at__isnull=True).select_related("customer")
    return list(
        Tour.objects.prefetch_related(
            Prefetch("bookings", queryset=active, to_attr="active_bookings")
        )
    )
