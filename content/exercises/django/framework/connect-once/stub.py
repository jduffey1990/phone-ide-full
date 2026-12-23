class Signal:
    def __init__(self):
        self.receivers = []

    def connect(self, receiver, dispatch_uid=None):
        self.receivers.append(receiver)

    def send(self, sender, **kwargs):
        return [(r, r(sender=sender, **kwargs)) for r in self.receivers]
