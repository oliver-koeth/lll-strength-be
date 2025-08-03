from sqlmodel import SQLModel, Field, Relationship, Column, JSON
from typing import List
from uuid import UUID, uuid4

class TrainingExecution(SQLModel, table=True):
    id: UUID = Field(default_factory=uuid4, primary_key=True)
    user_id: UUID = Field(foreign_key="user.id")
    workout_id: UUID = Field(foreign_key="workout.id")
    execution_date: str

    performed_exercises: List["ExerciseExecution"] = Relationship(back_populates="execution")

class ExerciseExecution(SQLModel, table=True):
    id: UUID = Field(default_factory=uuid4, primary_key=True)
    execution_id: UUID = Field(foreign_key="trainingexecution.id")
    exercise_id: UUID = Field(foreign_key="exercise.id")

    performed_sets: List[dict] = Field(sa_column=Column(JSON))  # list of dicts with repetitions, weight

    execution: TrainingExecution = Relationship(back_populates="performed_exercises")