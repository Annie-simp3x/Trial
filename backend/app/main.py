from fastapi import FastAPI
from strawberry.fastapi import GraphQLRouter
import strawberry
from typing import List, Optional
from datetime import date

# Data Models
@strawberry.type
class User:
    user_id: int
    name: str
    team: str
    role: str

@strawberry.type
class Activity:
    activity_id: int
    user_id: int
    date: date
    category: str
    sub_category: Optional[str]
    duration: Optional[int]
    intensity: Optional[str]
    mood_score: Optional[int]
    notes: Optional[str]

@strawberry.type
class Gamification:
    user_id: int
    xp_points: int
    streak_count: int
    badges: List[str]

# In-memory data store (replace with DB in prod)
users = []
activities = []
gamifications = []


@strawberry.type
class Query:
    @strawberry.field
    def get_user(self, user_id: int) -> Optional[User]:
        for user in users:
            if user.user_id == user_id:
                return user
        return None

    @strawberry.field
    def get_activities_for_user(self, user_id: int) -> List[Activity]:
        return [a for a in activities if a.user_id == user_id]

    @strawberry.field
    def get_gamification_for_user(self, user_id: int) -> Optional[Gamification]:
        for g in gamifications:
            if g.user_id == user_id:
                return g
        return None

@strawberry.type
class Mutation:
    @strawberry.mutation
    def log_activity(self, activity_id: int, user_id: int, date: date, category: str, sub_category: Optional[str], duration: Optional[int], intensity: Optional[str], mood_score: Optional[int], notes: Optional[str]) -> Activity:
        new_activity = Activity(activity_id=activity_id, user_id=user_id, date=date, category=category, sub_category=sub_category, duration=duration, intensity=intensity, mood_score=mood_score, notes=notes)
        activities.append(new_activity)
        # Update gamification points as example
        gam = next((g for g in gamifications if g.user_id == user_id), None)
        if not gam:
            gam = Gamification(user_id=user_id, xp_points=0, streak_count=0, badges=[])
            gamifications.append(gam)
        gam.xp_points += 10  # add 10 points per activity logged
        return new_activity

schema = strawberry.Schema(query=Query, mutation=Mutation)

app = FastAPI()
graphql_app = GraphQLRouter(schema)

app.include_router(graphql_app, prefix="/graphql")

@app.get("/")
async def root():
    return {"message": "Employee Extracurricular Activity Tracker API"}
