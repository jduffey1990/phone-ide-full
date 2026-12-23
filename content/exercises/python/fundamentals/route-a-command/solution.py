def route(command: str) -> str:
    match command.split():
        case ["go", direction]:
            return f"moving {direction}"
        case ["take", first, *rest]:
            return f"taking {1 + len(rest)}"
        case ["quit" | "exit"]:
            return "bye"
        case _:
            return "unknown"
