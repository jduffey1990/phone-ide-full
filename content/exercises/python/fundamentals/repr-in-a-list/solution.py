class Sku:

    def __init__(self, code: str):
        self.code = code

    def __repr__(self) -> str:
        return f"Sku({self.code!r})"
