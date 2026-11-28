from typing import Annotated

from fastapi import APIRouter, Body, Depends, Path

from src.trainings.api.dependencies import (
    get_create_workout_use_case,
    get_workout_use_case,
)
from src.trainings.api.schemas.workout import (
    CreateWorkout,
    WorkoutDetailResponse,
    WorkoutResponse,
)
from src.trainings.application.dto.workout import CreateWorkoutCommand
from src.trainings.application.ports.workout import (
    ICreateWorkoutUseCase,
    IGetWorkoutUseCase,
)

router = APIRouter(prefix="/workouts")


@router.get("/{workout_id}", response_model=WorkoutDetailResponse)
async def get(
    user_id,
    workout_id: Annotated[int, Path()],
    get_workout_use_case: Annotated[IGetWorkoutUseCase, Depends(get_workout_use_case)],
):
    return await get_workout_use_case(user_id, workout_id)


@router.post("/", response_model=WorkoutResponse)
async def create(
    user_id,
    data: Annotated[CreateWorkout, Body()],
    create_workout_use_case: Annotated[
        ICreateWorkoutUseCase, Depends(get_create_workout_use_case)
    ],
):
    command = CreateWorkoutCommand(
        user_id=user_id,
        name=data.name,
        description=data.description,
        public=data.public,
    )

    return await create_workout_use_case(command)
