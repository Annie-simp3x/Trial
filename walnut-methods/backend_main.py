import asyncio
from datetime import date, datetime
from typing import List, Optional

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from sqlalchemy import (Boolean, Column, Date, DateTime, Enum, ForeignKey, Integer, MetaData, String, create_engine, func)
from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine
from sqlalchemy.orm import declarative_base, relationship, sessionmaker
import enum

import strawberry
from strawberry.fastapi import GraphQLRouter

# Database setup
DATABASE_URL = "sqlite+aiosqlite:///./pulseplay.db"  # using SQLite for simplicity; replace with PostgreSQL URL

engine = create_async_engine(DATABASE_URL, echo=True)
async_session = sessionmaker(engine, expire_on_commit=False, class_=AsyncSession)

Base = declarative_base()
metadata = MetaData()


# Enum Types
class IntensityEnum(str, enum.Enum):
    low = "low"
    medium = "medium"
    high = "high"


# SQLAlchemy Models
class User(Base):
    __tablename__ = "users"

    user_id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    team = Column(String)
    role = Column(String)  # Could be 'employee', 'manager', 'admin'

    activities = relationship("Activity", back_populates="user")
    gamification = relationship("Gamification", uselist=False, back_populates="user")


class Activity(Base):
    __tablename__ = "activities"

    activity_id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.user_id"), nullable=False)
    date = Column(Date, nullable=False, default=date.today)
    category = Column(String, nullable=False)
    sub_category = Column(String)
    duration = Column(Integer, nullable=False)  # minutes
    intensity = Column(Enum(IntensityEnum), nullable=False)
    mood_score = Column(Integer, nullable=False)  # 1-5
    time_of_day = Column(String)  # e.g., "morning", "afternoon"
    notes = Column(String)

    user = relationship("User", back_populates="activities")


class Gamification(Base):
    __tablename__ = "gamification"

    user_id = Column(Integer, ForeignKey("users.user_id"), primary_key=True)
    xp_points = Column(Integer, default=0)
    streak_count = Column(Integer, default=0)
    badges = Column(String)  # JSON string or comma separated badges

    user = relationship("User", back_populates="gamification")


# Pydantic Schemas for input/output
class ActivityInput(BaseModel):
    user_id: int
    category: str
    sub_category: Optional[str]
    duration: int
    intensity: IntensityEnum
    mood_score: int = Field(ge=1, le=5)
    time_of_day: Optional[str]
    notes: Optional[str]


class ActivityOutput(BaseModel):
    activity_id: int
    user_id: int
    date: date
    category: str
    sub_category: Optional[str]
    duration: int
    intensity: str
    mood_score: int
    time_of_day: Optional[str]
    notes: Optional[str]


class GamificationOutput(BaseModel):
    user_id: int
    xp_points: int
    streak_count: int
    badges: Optional[str]


# Strawberry GraphQL types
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
    time_of_day: Optional[str]
    notes: Optional[str]


@strawberry.type
class GamificationType:
    user_id: int
    xp_points: int
    streak_count: int
    badges: Optional[str]


@strawberry.type
class Query:

    @strawberry.field
    async def activities(self, user_id: int) -> List[ActivityType]:
        async with async_session() as session:
            result = await session.execute(
                """
                SELECT * FROM activities WHERE user_id = :user_id ORDER BY date DESC
                """, {"user_id": user_id}
            )
            records = result.fetchall()
            return [
                ActivityType(
                    activity_id=r.activity_id,
                    user_id=r.user_id,
                    date=r.date.isoformat(),
                    category=r.category,
                    sub_category=r.sub_category,
                    duration=r.duration,
                    intensity=r.intensity.value if r.intensity else "",
                    mood_score=r.mood_score,
                    time_of_day=r.time_of_day,
                    notes=r.notes,
                ) for r in records
            ]

    @strawberry.field
    async def gamification(self, user_id: int) -> Optional[GamificationType]:
        async with async_session() as session:
            result = await session.execute(
                """
                SELECT * FROM gamification WHERE user_id = :user_id
                """, {"user_id": user_id}
            )
            r = result.fetchone()
            if r:
                return GamificationType(
                    user_id=r.user_id,
                    xp_points=r.xp_points,
                    streak_count=r.streak_count,
                    badges=r.badges,
                )
            return None


@strawberry.type
class Mutation:
    @strawberry.mutation
    async def add_activity(self, input: ActivityInput) -> ActivityType:
        async with async_session() as session:
            new_activity = Activity(
                user_id=input.user_id,
                date=date.today(),
                category=input.category,
                sub_category=input.sub_category,
                duration=input.duration,
                intensity=input.intensity,
                mood_score=input.mood_score,
                time_of_day=input.time_of_day,
                notes=input.notes,
            )
            session.add(new_activity)
            await session.commit()
            await session.refresh(new_activity)

            # Update gamification logic: add XP, increment streaks etc.
            gamification = await session.get(Gamification, input.user_id)
            if not gamification:
                gamification = Gamification(user_id=input.user_id, xp_points=0, streak_count=0, badges=None)
                session.add(gamification)

            # Simple XP logic: 10 points per activity, streak count update could be more sophisticated
            gamification.xp_points = (gamification.xp_points or 0) + 10
            gamification.streak_count = (gamification.streak_count or 0) + 1
            await session.commit()

            return ActivityType(
                activity_id=new_activity.activity_id,
                user_id=new_activity.user_id,
                date=new_activity.date.isoformat(),
                category=new_activity.category,
                sub_category=new_activity.sub_category,
                duration=new_activity.duration,
                intensity=new_activity.intensity.value if new_activity.intensity else "",
                mood_score=new_activity.mood_score,
                time_of_day=new_activity.time_of_day,
                notes=new_activity.notes,
            )


schema = strawberry.Schema(query=Query, mutation=Mutation)

app = FastAPI()

# CORS for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

gql_app = GraphQLRouter(schema)

app.include_router(gql_app, prefix="/graphql")


@app.on_event("startup")
async def on_startup():
    # Create tables
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)


# Simple root endpoint
@app.get("/")
async def root():
    return {"message": "PulsePlay backend running"}


# Run with: uvicorn backend_main:app --reload
