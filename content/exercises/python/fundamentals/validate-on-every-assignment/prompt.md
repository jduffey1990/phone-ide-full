A booking must be at least one night, and changing `nights` later is checked.
But `Booking('ann', 0)` is accepted without complaint.

Make an invalid night count raise `ValueError` at creation too, with the check written once.
