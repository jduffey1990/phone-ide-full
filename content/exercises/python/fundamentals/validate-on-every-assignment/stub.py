class Booking:

    def __init__(self, guest: str, nights: int):
        self.guest = guest
        self._nights = nights

    @property
    def nights(self) -> int:
        return self._nights

    @nights.setter
    def nights(self, value: int) -> None:
        if value < 1:
            raise ValueError("a booking is at least one night")
        self._nights = value
