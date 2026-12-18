#modelo tablas sql
from sqlalchemy import Column, Integer, String, DateTime, func, ForeignKey
from app.db.base import Base
class User(Base):
  __tablename__ = "User"

  id = Column(Integer, primary_key=True, index=True)
  name = Column(String(100), nullable=False)
  email = Column(String(255), unique=True, index=True, nullable=False)
  password = Column(String(255), nullable=False)
  rol = Column(String(10), nullable=False)
  created_at = Column(DateTime(timezone=True), server_default=func.now())
  organization_id = Column(Integer, ForeignKey("organization.id", ondelete="CASCADE"), nullable=False)