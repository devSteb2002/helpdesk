from sqlalchemy import Column, Integer, String, Text, ForeignKey, func, DateTime
from sqlalchemy.orm import relationship
from app.db.base import Base

class Ticket(Base):
  __tablename__ = "Tickets"

  id = Column(Integer, primary_key=True, index=True)
  title = Column(String(200), nullable=False)
  description = Column(Text, nullable=True)
  status = Column(String(30), default="open", nullable=False)
  created_at = Column(DateTime(timezone=True), server_default=func.now())
  user_id = Column(Integer, ForeignKey("User.id", ondelete="CASCADE"), nullable=False)

  user = relationship("User", back_populates="Tickets")




