def drop_cancelled(bookings):
    return [b for b in bookings if b["status"] != "cancelled"]
