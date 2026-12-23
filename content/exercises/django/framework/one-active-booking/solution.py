from django.db import models
from django.db.models import Q


class Booking(models.Model):
    tour = models.ForeignKey("Tour", on_delete=models.PROTECT, related_name="bookings")
    customer = models.ForeignKey("Customer", on_delete=models.CASCADE, related_name="bookings")
    seats = models.PositiveSmallIntegerField()
    cancelled_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["tour", "customer"],
                condition=Q(cancelled_at__isnull=True),
                name="one_active_booking_per_customer_tour",
            ),
        ]
