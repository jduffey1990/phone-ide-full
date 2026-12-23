from django.db.models import Count


def tour_stats():
    return Tour.objects.annotate(
        booking_count=Count("bookings", distinct=True),
        review_count=Count("reviews", distinct=True),
    )
