from typing import Annotated

from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from src.core.cache import redis_client
from src.shared.api.dependencies import get_db_session, get_uow
from src.trainings.application.decorators.caches.workout.delete_workout import (
    CachedDeleteWorkoutUseCase,
)
from src.trainings.application.decorators.caches.workout.get_workout import (
    CachedGetWorkoutUseCase,
)
from src.trainings.application.decorators.caches.workout.update_workout import (
    CachedUpdateWorkoutUseCase,
)
from src.trainings.application.ports.workout import (
    ICreateWorkoutUseCase,
    IDeleteWorkoutUseCase,
    IGetWorkoutUseCase,
    IUpdateWorkoutUseCase,
    IWorkoutCache,
    IWorkoutReader,
)
from src.trainings.application.use_cases.workout.create_workout import (
    CreateWorkoutUseCase,
    IUnitOfWorkWorkoutCreator,
)
from src.trainings.application.use_cases.workout.delete_workout import (
    DeleteWorkoutUseCase,
    IUnitOfWorkWorkoutDeleter,
)
from src.trainings.application.use_cases.workout.get_workout import GetWorkoutUseCase
from src.trainings.application.use_cases.workout.update_workout import (
    IUnitOfWorkWorkoutUpdater,
    UpdateWorkoutUseCase,
)
from src.trainings.infrastructure.caches.workout_cache import WorkoutCache
from src.trainings.infrastructure.readers.workout_reader import WorkoutReader


def get_workout_reader(
    session: Annotated[AsyncSession, Depends(get_db_session)],
) -> IWorkoutReader:
    return WorkoutReader(session)


def get_workout_cache() -> IWorkoutCache:
    return WorkoutCache(redis_client)


def get_workout_use_case(
    workout_reader: Annotated[IWorkoutReader, Depends(get_workout_reader)],
    workout_cache: Annotated[IWorkoutCache, Depends(get_workout_cache)],
) -> IGetWorkoutUseCase:
    base_use_case = GetWorkoutUseCase(workout_reader)

    return CachedGetWorkoutUseCase(base_use_case, workout_cache)


def get_create_workout_use_case(
    uow: Annotated[IUnitOfWorkWorkoutCreator, Depends(get_uow)],
) -> ICreateWorkoutUseCase:
    return CreateWorkoutUseCase(uow)


def get_update_workout_use_case(
    uow: Annotated[IUnitOfWorkWorkoutUpdater, Depends(get_uow)],
    workout_cache: Annotated[IWorkoutCache, Depends(get_workout_cache)],
) -> IUpdateWorkoutUseCase:
    base_use_case = UpdateWorkoutUseCase(uow)

    return CachedUpdateWorkoutUseCase(base_use_case, workout_cache)


def get_delete_workout_use_case(
    uow: Annotated[IUnitOfWorkWorkoutDeleter, Depends(get_uow)],
    workout_cache: Annotated[IWorkoutCache, Depends(get_workout_cache)],
) -> IDeleteWorkoutUseCase:
    base_use_case = DeleteWorkoutUseCase(uow)

    return CachedDeleteWorkoutUseCase(base_use_case, workout_cache)
