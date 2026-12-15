#modelo tablas sql
from sqlalchemy import Column, Integer, String


class User():
  __tablename__ = "User"

  id = Column(Integer, primary_key=True, index=True)