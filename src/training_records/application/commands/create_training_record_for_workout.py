from typing import Protocol
from uuid import UUID

from src.shared.domain.value_objects.entity_title import EntityTitle
from src.training_records.application.dto import (
    CreateTrainingRecordForWorkoutCommand,
    WorkoutInfo,
)
from src.training_records.application.exceptions import EmptyWorkoutError
from src.training_records.application.mappers.performed_exercise_mapper import (
    PerformedExerciseMapper,
)
from src.training_records.application.ports import IUnitOfWorkTrainingRecordCreator
from src.training_records.domain.models.training_record import TrainingRecord
from src.training_records.domain.value_objects.time_period import TimePeriod
from src.training_records.domain.value_objects.time_stamp import TimeStamp
from src.training_records.domain.value_objects.workout_exercise import WorkoutExercise
from src.training_records.domain.value_objects.workout_reference import WorkoutReference


class IWorkoutInfoGateway(Protocol):
    async def get_exercises_from_workout(
        self, user_id: UUID, workout_id: int, day_id: int
    ) -> WorkoutInfo: ...


class CreateTrainingRecordForWorkout:
    def __init__(
        self,
        unit_of_work: IUnitOfWorkTrainingRecordCreator,
        workout_exercise_gateway: IWorkoutInfoGateway,
    ) -> None:
        self._uow = unit_of_work
        self._gateway = workout_exercise_gateway

    async def __call__(
        self, command: CreateTrainingRecordForWorkoutCommand
    ) -> TrainingRecord:
        workout_info = await self._gateway.get_exercises_from_workout(
            user_id=command.user_id,
            workout_id=command.workout_id,
            day_id=command.day_id,
        )
        if workout_info.exercises == []:
            raise EmptyWorkoutError()

        performed_exercises = PerformedExerciseMapper.to_domain(
            performed_exercise_inputs=command.performed_exercises
        )
        workout_exercises = [
            WorkoutExercise(exercise_id=e.exercise_id, exercise_order=e.exercise_order)
            for e in workout_info.exercises
        ]

        training_record = TrainingRecord.create_for_workout(
            id=command.id,
            user_id=command.user_id,
            workout_reference=WorkoutReference(
                workout_id=command.workout_id, day_id=command.day_id
            ),
            name=EntityTitle(value=workout_info.name),
            period=TimePeriod(
                started_at=TimeStamp(value=command.started_at),
                finished_at=TimeStamp(value=command.finished_at),
            ),
            workout_exercises=workout_exercises,
            performed_exercises=performed_exercises,
        )

        async with self._uow:
            await self._uow.tr_record_repo.create(training_record=training_record)

            await self._uow.commit()

        return training_record
