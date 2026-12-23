def ticket_number(ref: str) -> str:
    return ref.removeprefix("TICKET-")
