def tours_with_active_bookings():
    tours = list(Tour.objects.prefetch_related("bookings"))
    for tour in tours:
        tour.active_bookings = list(
            tour.bookings.filter(cancelled_at__isnull=True).select_related("customer")
        )
    return tours
