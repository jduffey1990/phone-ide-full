from django.db import models


class Booking(models.Model):
    tour = models.ForeignKey("Tour", on_delete=models.PROTECT, related_name="bookings")
    customer = models.ForeignKey("Customer", on_delete=models.CASCADE, related_name="bookings")
    seats = models.PositiveSmallIntegerField()
    cancelled_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        constraints = []
