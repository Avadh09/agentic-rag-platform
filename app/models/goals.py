from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy import func

from app.db.base import Base

class Goals(Base):

    __tablename__ = "goals"

    id = Column(Integer, primary_key=True, index=True)

    text = Column(String(100), nullable=False)

    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)