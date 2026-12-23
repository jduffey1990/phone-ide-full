def make_senders(channels: list) -> list:
    return [lambda: f"sent via {channel}" for channel in channels]
