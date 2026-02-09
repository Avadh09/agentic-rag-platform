from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.deps import get_db
from app.models.goals import Goals
from app.schemas.goals import GoalCreate, GoalRead

router = APIRouter(prefix="/goals", tags=["goals"])

@router.post("", response_model=GoalRead)
def create_goal(payload: GoalCreate, db: Session = Depends(get_db)):

    # 1) convert validated input -> ORM object
    goal = Goals(text=payload.text)

    # 2) stage + commit
    db.add(goal)
    db.commit()

    # 3) refresh loads DB-generated fields (id, created_at)
    db.refresh(goal)

    # 4) return ORM object (response_model converts it)
    return goal

