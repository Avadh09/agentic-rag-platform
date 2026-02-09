from pydantic import BaseModel, Field, ConfigDict

class GoalCreate(BaseModel):
    text: str = Field(min_length=1, max_length=100)

class GoalRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)  # lets Pydantic read from ORM objects
    id: int
    text: str
    created_at: object  # we can tighten to datetime later