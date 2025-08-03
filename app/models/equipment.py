from sqlmodel import SQLModel, Field, Optional
from uuid import UUID, uuid4

class Equipment(SQLModel, table=True):
    id: UUID = Field(default_factory=uuid4, primary_key=True)
    name: str
    type: str
    weight: Optional[float]
    notes: Optional[str]