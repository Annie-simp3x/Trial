from sqlalchemy import Column, Integer, String, Date, ForeignKey, Enum, Text
from sqlalchemy.orm import relationship
from sqlalchemy.ext.declarative import declarative_base
import enum

Base = declarative_base()

class IntensityEnum(str, enum.Enum):
    low = "low"
    medium = "medium"
    high = "high"

class User(Base):
    __tablename__ = "users"

    user_id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    team = Column(String, nullable=True)
    role = Column(String, nullable=True)  # Could be "employee", "manager", "admin"

    activities = relationship("Activity", back_populates="user")
    gamification = relationship("Gamification", back_populates="user", uselist=False)

class Activity(Base):
    __tablename__ = "activities"

    activity_id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.user_id"), nullable=False)
    date = Column(Date, nullable=False)
    category = Column(String, nullable=False)
    sub_category = Column(String, nullable=True)
    duration = Column(Integer, nullable=False)  # minutes
    intensity = Column(Enum(IntensityEnum), nullable=False)
    mood_score = Column(Integer, nullable=False)  # 1-5
    notes = Column(Text, nullable=True)
    time_of_day = Column(String, nullable=True)  # e.g., morning, afternoon, evening

    user = relationship("User", back_populates="activities")

class Gamification(Base):
    __tablename__ = "gamifications"

    gamification_id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.user_id"), nullable=False, unique=True)
    xp_points = Column(Integer, default=0)
    streak_count = Column(Integer, default=0)
    badges = Column(String, default="")  # CSV or JSON string of badges

    user = relationship("User", back_populates="gamification")
