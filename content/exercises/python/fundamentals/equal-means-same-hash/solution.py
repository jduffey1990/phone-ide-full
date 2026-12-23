class Email:

    def __init__(self, address: str):
        self.address = address

    def __eq__(self, other):
        if not isinstance(other, Email):
            return NotImplemented
        return self.address.casefold() == other.address.casefold()

    def __hash__(self) -> int:
        return hash(self.address.casefold())
