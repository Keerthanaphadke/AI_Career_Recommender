from sqlalchemy import Column, Integer, String, Text, ForeignKey, DateTime, func
from sqlalchemy.orm import relationship
from .database import Base

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100))
    email = Column(String, unique=True, nullable=False)
    interests = Column(Text)
    skills = Column(Text)
    password= Column(Text)

    

class Recommendation(Base):
    __tablename__ = "recommendations"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    roadmap = Column(Text)
    advantages = Column(Text)
    disadvantages = Column(Text)
    top_colleges = Column(Text)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

   
