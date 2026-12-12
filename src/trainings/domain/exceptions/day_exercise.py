from src.shared.domain.exceptions import DomainError


class DayExerciseNotFound(DomainError):
    def __init__(self, exercise_id: int) -> None:
        super().__init__(f"TrainingDay dont contain exercise with id: {exercise_id}")


class DayExerciseOrderIntegrityError(DomainError):
    def __init__(self, exercise_order: int) -> None:
        super().__init__(
            f"New exercise order must be between existing exercises, got {exercise_order}"
        )
