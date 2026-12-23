def occupants(bookings: list, cancelled: set) -> dict:
    return {room: guest for guest, room in bookings if guest not in cancelled}
