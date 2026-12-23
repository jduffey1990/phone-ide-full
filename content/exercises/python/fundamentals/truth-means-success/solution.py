class Result:

    def __init__(self, ok: bool, warnings: list):
        self.ok = ok
        self.warnings = warnings

    def __len__(self) -> int:
        return len(self.warnings)

    def __bool__(self) -> bool:
        return self.ok
