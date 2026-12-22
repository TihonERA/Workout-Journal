from src.shared.domain.exceptions import DomainError


class WorkoutExerciseMismatchErrorError(DomainError):
    def __init__(self) -> None:
        super().__init__("Performed exercises do not match the workout exercises")


class TrainingRecordEmptyError(DomainError):
    def __init__(self) -> None:
        super().__init__("Training record must contain at least one exercise")


class InvalidPerformedExercisesOrderError(DomainError):
    def __init__(self) -> None:
        super().__init__("Performed exercises order must be sequential")


class TrainingRecordAccessDeniedError(DomainError):
    def __init__(self) -> None:
        super().__init__("Access to this training record is denied")
