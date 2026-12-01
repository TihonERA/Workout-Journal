from pydantic import TypeAdapter

from src.trainings.application.dto.training_day import TrainingDayReadDTO


class TrainingDayCacheSerializer:
    _training_day_adapter = TypeAdapter(TrainingDayReadDTO)

    @classmethod
    def to_json(cls, training_day: TrainingDayReadDTO) -> str:
        return cls._training_day_adapter.dump_json(training_day).decode()

    @classmethod
    def from_json(cls, training_day_json: str | bytes) -> TrainingDayReadDTO:
        return cls._training_day_adapter.validate_json(training_day_json)
