def make_senders(channels: list) -> list:
    return [lambda channel=channel: f"sent via {channel}" for channel in channels]
