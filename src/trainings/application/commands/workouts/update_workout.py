from src.shared.domain.value_objects.entity_title import EntityTitle
from src.trainings.application.dto.workout import UpdateWorkoutCommand
from src.trainings.application.exceptions.workout import WorkoutNotFoundError
from src.trainings.application.ports.workout_uow import IUnitOfWorkWorkoutEditor
from src.trainings.domain.models.workout import Workout


class UpdateWorkoutUseCase:
    def __init__(self, unit_of_work: IUnitOfWorkWorkoutEditor) -> None:
        self._uow = unit_of_work

    async def __call__(self, command: UpdateWorkoutCommand) -> Workout:
        async with self._uow:
            workout = await self._uow.workout_repo.get(command.workout_id)

            if workout is None:
                raise WorkoutNotFoundError(command.workout_id)
            workout.ensure_ownership(command.user_id)

            if (
                command.name is None
                and command.description is None
                and command.public is None
            ):
                return workout

            workout.update(
                name=EntityTitle(command.name) if command.name else None,
                description=command.description,
                public=command.public,
            )

            workout = await self._uow.workout_repo.save(workout)
            await self._uow.commit()

            return workout
