from sqlalchemy import String, Column, Integer, DateTime, func
from app.db.base import Base

class Organization(Base):
  __tablename__ = "organization"

  id = Column(Integer, primary_key=True, index=True)
  name = Column(String(200), nullable=False)
  created_at = Column(DateTime(timezone=True), server_default=func.now())