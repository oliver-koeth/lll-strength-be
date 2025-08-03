from sqlmodel import SQLModel, Field, Relationship
from typing import List, Optional
from uuid import UUID, uuid4
from .profile import UserProfile

class User(SQLModel, table=True):
    id: UUID = Field(default_factory=uuid4, primary_key=True)
    name: str
    email: str
    date_of_birth: Optional[str]
    gender: Optional[str]

    profile: Optional["UserProfile"] = Relationship(back_populates="user")
