from typing import Annotated

from fastapi import APIRouter, Body, Depends, Path

from src.trainings.workout.api.dependencies import (
    get_create_workout_use_case,
    get_delete_workout_use_case,
    get_update_workout_use_case,
    get_workout_use_case,
)
from src.trainings.workout.api.schemas import (
    CreateWorkout,
    UpdateWorkout,
    WorkoutDetailResponse,
    WorkoutResponse,
)
from src.trainings.workout.application.dto import (
    CreateWorkoutCommand,
    UpdateWorkoutCommand,
)
from src.trainings.workout.application.ports import (
    ICreateWorkoutUseCase,
    IDeleteWorkoutUseCase,
    IGetWorkoutUseCase,
    IUpdateWorkoutUseCase,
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


@router.patch("/{workout_id}", response_model=WorkoutResponse)
async def update(
    user_id,
    workout_id: Annotated[int, Path()],
    data: Annotated[UpdateWorkout, Body()],
    update_workout_use_case: Annotated[
        IUpdateWorkoutUseCase, Depends(get_update_workout_use_case)
    ],
):
    command = UpdateWorkoutCommand(
        user_id=user_id,
        workout_id=workout_id,
        name=data.name,
        description=data.description,
        public=data.public,
    )

    return await update_workout_use_case(command)


@router.delete("/{workout_id}")
async def delete(
    user_id,
    workout_id: Annotated[int, Path()],
    delete_workout_use_case: Annotated[
        IDeleteWorkoutUseCase, Depends(get_delete_workout_use_case)
    ],
):
    return await delete_workout_use_case(user_id, workout_id)
