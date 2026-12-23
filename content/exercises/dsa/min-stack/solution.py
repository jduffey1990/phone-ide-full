class MinStack:
    def __init__(self) -> None:
        self.sta = []
        self.mini = []

    def push(self, x: int) -> None:
        self.sta.append(x)
        if len(self.mini) != 0:
            self.mini.append(self.check_min(self.mini[-1], x))
        else:
            self.mini.append(x)

    def pop(self) -> None:
        self.sta.pop()
        self.mini.pop()

    def top(self) -> int:
        return self.sta[-1]

    def get_min(self) -> int:
        return self.mini[-1]

    def check_min(self, a: int, b: int) -> int:
        return min(a, b)
