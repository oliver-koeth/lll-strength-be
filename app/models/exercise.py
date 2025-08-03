from sqlmodel import SQLModel, Field, Column, JSON
from typing import List, Optional
from uuid import UUID, uuid4

class Exercise(SQLModel, table=True):
    id: UUID = Field(default_factory=uuid4, primary_key=True)
    name: str
    description: str
    category: Optional[str]
    equipment_required: List[str] = Field(sa_column=Column(JSON))
    primary_muscles: List[str] = Field(sa_column=Column(JSON))
    secondary_muscles: Optional[List[str]] = Field(sa_column=Column(JSON))
    instructions: Optional[str]