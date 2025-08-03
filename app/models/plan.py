from sqlmodel import SQLModel, Field, Relationship, Column, JSON
from typing import List, Optional
from uuid import UUID, uuid4

class TrainingPlan(SQLModel, table=True):
    id: UUID = Field(default_factory=uuid4, primary_key=True)
    name: str
    user_id: UUID = Field(foreign_key="user.id")
    start_date: str
    end_date: Optional[str]
    workouts: List["Workout"] = Relationship(back_populates="plan")

class Workout(SQLModel, table=True):
    id: UUID = Field(default_factory=uuid4, primary_key=True)
    name: str
    plan_id: UUID = Field(foreign_key="trainingplan.id")
    scheduled_date: str

    exercises: List["WorkoutExercise"] = Relationship(back_populates="workout")

class WorkoutExercise(SQLModel, table=True):
    id: UUID = Field(default_factory=uuid4, primary_key=True)
    workout_id: UUID = Field(foreign_key="workout.id")
    exercise_id: UUID = Field(foreign_key="exercise.id")

    sets: int
    repetitions: int
    intensity: str
    rest_period: Optional[str]

    workout: Workout = Relationship(back_populates="exercises")