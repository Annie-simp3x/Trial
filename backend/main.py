import asyncio
from typing import List, Optional
from datetime import date, datetime

import strawberry
from strawberry.fastapi import GraphQLRouter
from fastapi import FastAPI
from sqlalchemy import (Column, Integer, String, Date, ForeignKey, Enum, Text,
                        create_engine, DateTime, func)
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, relationship, Session
import enum

# SQLAlchemy setup
DATABASE_URL = "sqlite+aiosqlite:///./test.db"  # for demo use SQLite async

engine = create_engine(
    DATABASE_URL, connect_args={"check_same_thread": False}, future=True
)
SessionLocal = sessionmaker(bind=engine, class_=Session, expire_on_commit=False)

Base = declarative_base()


class IntensityEnum(enum.Enum):
    low = "low"
    medium = "medium"
    high = "high"


class User(Base):
    __tablename__ = "users"
    user_id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    team = Column(String)
    role = Column(String)  # e.g., employee, manager, admin

    activities = relationship("Activity", back_populates="user")
    gamification = relationship("Gamification", back_populates="user", uselist=False)


class Activity(Base):
    __tablename__ = "activities"
    activity_id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.user_id"))
    date = Column(Date, default=func.current_date())
    category = Column(String)
    sub_category = Column(String, nullable=True)
    duration = Column(Integer)  # in minutes
    intensity = Column(Enum(IntensityEnum))
    mood_score = Column(Integer)  # 1-5
    notes = Column(Text, nullable=True)
    time_of_day = Column(String, nullable=True)  # Optional as per spec

    user = relationship("User", back_populates="activities")


class Gamification(Base):
    __tablename__ = "gamification"
    user_id = Column(Integer, ForeignKey("users.user_id"), primary_key=True)
    xp_points = Column(Integer, default=0)
    streak_count = Column(Integer, default=0)
    badges = Column(Text)  # Comma-separated badge names

    user = relationship("User", back_populates="gamification")


# Create tables
Base.metadata.create_all(bind=engine)


# Strawberry GraphQL types
@strawberry.type
class UserType:
    user_id: int
    name: str
    team: Optional[str]
    role: Optional[str]


@strawberry.type
class ActivityType:
    activity_id: int
    user_id: int
    date: str
    category: str
    sub_category: Optional[str]
    duration: int
    intensity: str
    mood_score: int
    notes: Optional[str]
    time_of_day: Optional[str]


@strawberry.type
class GamificationType:
    user_id: int
    xp_points: int
    streak_count: int
    badges: Optional[str]


@strawberry.type
class Query:
    @strawberry.field
    def get_user(self, user_id: int) -> Optional[UserType]:
        with SessionLocal() as session:
            user = session.query(User).filter(User.user_id == user_id).first()
            if user:
                return UserType(
                    user_id=user.user_id,
                    name=user.name,
                    team=user.team,
                    role=user.role
                )
            return None

    @strawberry.field
    def get_activities_by_user(
            self, user_id: int, start_date: Optional[str] = None, end_date: Optional[str] = None
    ) -> List[ActivityType]:
        with SessionLocal() as session:
            query = session.query(Activity).filter(Activity.user_id == user_id)
            if start_date:
                query = query.filter(Activity.date >= datetime.fromisoformat(start_date).date())
            if end_date:
                query = query.filter(Activity.date <= datetime.fromisoformat(end_date).date())
            activities = query.all()
            return [
                ActivityType(
                    activity_id=a.activity_id,
                    user_id=a.user_id,
                    date=a.date.isoformat(),
                    category=a.category,
                    sub_category=a.sub_category,
                    duration=a.duration,
                    intensity=a.intensity.value if a.intensity else "",
                    mood_score=a.mood_score,
                    notes=a.notes,
                    time_of_day=a.time_of_day
                ) for a in activities
            ]

    @strawberry.field
    def get_gamification(self, user_id: int) -> Optional[GamificationType]:
        with SessionLocal() as session:
            g = session.query(Gamification).filter(Gamification.user_id == user_id).first()
            if g:
                return GamificationType(
                    user_id=g.user_id,
                    xp_points=g.xp_points,
                    streak_count=g.streak_count,
                    badges=g.badges
                )
            return None


@strawberry.input
class ActivityInput:
    user_id: int
    category: str
    sub_category: Optional[str]
    duration: int
    intensity: str
    mood_score: int
    notes: Optional[str]
    time_of_day: Optional[str]
    date: Optional[str]


@strawberry.type
class Mutation:
    @strawberry.mutation
    def log_activity(self, info, input: ActivityInput) -> ActivityType:
        with SessionLocal() as session:
            # Validate intensity
            try:
                intensity_enum = IntensityEnum[input.intensity.lower()]
            except KeyError:
                intensity_enum = IntensityEnum.low

            activity = Activity(
                user_id=input.user_id,
                category=input.category,
                sub_category=input.sub_category,
                duration=input.duration,
                intensity=intensity_enum,
                mood_score=input.mood_score,
                notes=input.notes,
                time_of_day=input.time_of_day,
            )
            if input.date:
                activity.date = datetime.fromisoformat(input.date).date()
            session.add(activity)
            session.commit()
            session.refresh(activity)

            # Update gamification XP points and streak (simple example)
            gamification = session.query(Gamification).filter(Gamification.user_id == input.user_id).first()
            if not gamification:
                gamification = Gamification(
                    user_id=input.user_id,
                    xp_points=10,  # base points
                    streak_count=1,
                    badges=""
                )
                session.add(gamification)
            else:
                gamification.xp_points += 10
                gamification.streak_count += 1
            session.commit()

            return ActivityType(
                activity_id=activity.activity_id,
                user_id=activity.user_id,
                date=activity.date.isoformat(),
                category=activity.category,
                sub_category=activity.sub_category,
                duration=activity.duration,
                intensity=activity.intensity.value if activity.intensity else "",
                mood_score=activity.mood_score,
                notes=activity.notes,
                time_of_day=activity.time_of_day
            )


schema = strawberry.Schema(query=Query, mutation=Mutation)

graphql_app = GraphQLRouter(schema)

app = FastAPI()
app.include_router(graphql_app, prefix="/graphql")


@app.get("/")
async def root():
    return {"message": "Employee Extracurricular Activity Tracker API"}


if __name__ == "__main__":
    import uvicorn

    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
