from src.shared.application.exceptions import ApplicationError


class EmptyWorkoutError(ApplicationError):
    def __init__(self) -> None:
        super().__init__("Workout doesn't have exercises in this day")
