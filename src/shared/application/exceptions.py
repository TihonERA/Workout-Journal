class ApplicationError(Exception):
    def __init__(self, detail: str | None = None) -> None:
        super().__init__(detail)
