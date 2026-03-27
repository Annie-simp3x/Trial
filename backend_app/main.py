import asyncio
from typing import List, Optional
from datetime import date, datetime

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from starlette.graphql import GraphQLApp
import strawberry
from strawberry.fastapi import GraphQLRouter
from sqlalchemy import create_engine, Column, Integer, String, Date, ForeignKey, Float, DateTime, JSON
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, relationship

# Database setup
DATABASE_URL = "sqlite:///./test.db"  # Placeholder, replace with PostgreSQL URL

engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

# Data Models
class User(Base):
    __tablename__ = "users"
    user_id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    team = Column(String, nullable=True)
    role = Column(String, nullable=True)

    activities = relationship("Activity", back_populates="user")
    gamification = relationship("Gamification", back_populates="user", uselist=False)

class Activity(Base):
    __tablename__ = "activities"
    activity_id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.user_id"), nullable=False)
    date = Column(Date, default=date.today)
    activity_name = Column(String, nullable=False)
    category = Column(String, nullable=False)
    sub_category = Column(String, nullable=True)
    duration = Column(Integer, nullable=False)  # in minutes
    intensity = Column(String, nullable=True)  # low, medium, high
    mood_score = Column(Integer, nullable=True)  # 1-5
    time_of_day = Column(String, nullable=True)
    notes = Column(String, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)

    user = relationship("User", back_populates="activities")

class Gamification(Base):
    __tablename__ = "gamification"
    gamification_id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.user_id"), unique=True, nullable=False)
    xp_points = Column(Integer, default=0)
    streak_count = Column(Integer, default=0)
    badges = Column(String, nullable=True)  # Comma separated badge names

    user = relationship("User", back_populates="gamification")

# Strawberry GraphQL Types
@strawberry.type
class ActivityType:
    activity_id: int
    user_id: int
    date: str
    activity_name: str
    category: str
    sub_category: Optional[str]
    duration: int
    intensity: Optional[str]
    mood_score: Optional[int]
    time_of_day: Optional[str]
    notes: Optional[str]

@strawberry.type
class GamificationType:
    xp_points: int
    streak_count: int
    badges: Optional[str]

@strawberry.type
class UserType:
    user_id: int
    name: str
    team: Optional[str]
    role: Optional[str]

    activities: List[ActivityType]
    gamification: Optional[GamificationType]

# Dependency to get DB session
from fastapi import Depends
from sqlalchemy.orm import Session

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# GraphQL Resolvers
@strawberry.type
class Query:

    @strawberry.field
    def user(self, info, user_id: int) -> Optional[UserType]:
        db: Session = info.context["db"]
        user = db.query(User).filter(User.user_id == user_id).first()
        if not user:
            return None
        return UserType(
            user_id=user.user_id,
            name=user.name,
            team=user.team,
            role=user.role,
            activities=[ActivityType(
                activity_id=a.activity_id,
                user_id=a.user_id,
                date=a.date.isoformat(),
                activity_name=a.activity_name,
                category=a.category,
                sub_category=a.sub_category,
                duration=a.duration,
                intensity=a.intensity,
                mood_score=a.mood_score,
                time_of_day=a.time_of_day,
                notes=a.notes
            ) for a in user.activities],
            gamification=GamificationType(
                xp_points=user.gamification.xp_points if user.gamification else 0,
                streak_count=user.gamification.streak_count if user.gamification else 0,
                badges=user.gamification.badges if user.gamification else None
            ) if user.gamification else None
        )

@strawberry.type
class Mutation:

    @strawberry.mutation
    def log_activity(self, info, user_id: int, activity_name: str, category: str, duration: int, sub_category: Optional[str] = None,
                     intensity: Optional[str] = None, mood_score: Optional[int] = None, time_of_day: Optional[str] = None,
                     notes: Optional[str] = None) -> ActivityType:
        db: Session = info.context["db"]
        new_activity = Activity(
            user_id=user_id,
            date=date.today(),
            activity_name=activity_name,
            category=category,
            sub_category=sub_category,
            duration=duration,
            intensity=intensity,
            mood_score=mood_score,
            time_of_day=time_of_day,
            notes=notes
        )
        db.add(new_activity)
        db.commit()
        db.refresh(new_activity)

        # Gamification logic update (simplified)
        gam = db.query(Gamification).filter(Gamification.user_id == user_id).first()
        if not gam:
            gam = Gamification(user_id=user_id, xp_points=10, streak_count=1, badges=None)
            db.add(gam)
        else:
            gam.xp_points += 10
            gam.streak_count += 1
        db.commit()

        return ActivityType(
            activity_id=new_activity.activity_id,
            user_id=new_activity.user_id,
            date=new_activity.date.isoformat(),
            activity_name=new_activity.activity_name,
            category=new_activity.category,
            sub_category=new_activity.sub_category,
            duration=new_activity.duration,
            intensity=new_activity.intensity,
            mood_score=new_activity.mood_score,
            time_of_day=new_activity.time_of_day,
            notes=new_activity.notes
        )

schema = strawberry.Schema(query=Query, mutation=Mutation)

app = FastAPI()

# CORS middleware allowing frontend access
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"] ,  # Adjust for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.on_event("startup")
async def startup():
    Base.metadata.create_all(bind=engine)


@app.middleware("http")
async def db_session_middleware(request, call_next):
    response = None
    try:
        request.state.db = SessionLocal()
        response = await call_next(request)
    finally:
        request.state.db.close()
    return response


def get_context(request):
    return {"db": request.state.db}

graphql_app = GraphQLRouter(schema, context_getter=get_context)
app.include_router(graphql_app, prefix="/graphql")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
