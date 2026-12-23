class Signal:
    def __init__(self):
        self.receivers = []

    def connect(self, receiver, dispatch_uid=None):
        key = ("uid", dispatch_uid) if dispatch_uid is not None else ("id", id(receiver))
        if all(k != key for k, _ in self.receivers):
            self.receivers.append((key, receiver))

    def send(self, sender, **kwargs):
        return [(r, r(sender=sender, **kwargs)) for _, r in self.receivers]
