from sqlmodel import SQLModel, Field, Relationship, Column, JSON
from typing import Dict, List, Optional
from uuid import UUID, uuid4
from .user import User

class UserProfile(SQLModel, table=True):
    id: UUID = Field(default_factory=uuid4, primary_key=True)
    user_id: UUID = Field(foreign_key="user.id")
    user: "User" = Relationship(back_populates="profile")

    environments: Dict[str, List[str]] = Field(sa_column=Column(JSON))
    max_intensity: Dict[str, float] = Field(sa_column=Column(JSON))  # exercise_id -> weight
