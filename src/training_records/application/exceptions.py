from uuid import UUID

from src.shared.application.exceptions import ApplicationError


class EmptyWorkoutError(ApplicationError):
    def __init__(self) -> None:
        super().__init__("Workout doesn't have exercises in this day")


class WorkoutInfoNotFoundError(ApplicationError):
    def __init__(self, workout_id: int) -> None:
        super().__init__(
            f"Couln't get workout information: workout with id: {workout_id} doesn't exist"
        )


class WorkoutDayInfoNotFoundError(ApplicationError):
    def __init__(self, workout_id: int, day_id: int) -> None:
        super().__init__(
            f"Couldn't get workout information: workout with id: {workout_id} doesn't have a day with id: {day_id}"
        )


class TrainingRecordNotFoundError(ApplicationError):
    def __init__(self, training_record_id: UUID) -> None:
        super().__init__(f"Training record with id: {training_record_id} was not found")
