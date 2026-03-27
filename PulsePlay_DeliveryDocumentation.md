# PulsePlay - Employee Extracurricular Activity Tracker

## Overview
PulsePlay is an AI-powered (future scope) employee extracurricular activity tracker designed to encourage and monitor employee engagement outside of work. The MVP includes features for activity logging, gamification, analytics, notifications, and routing.

---

## Architecture

- **Frontend:** ReactJS with React Router for navigation
- **Backend:** Python FastAPI exposing REST and GraphQL APIs
- **Database:** PostgreSQL for data persistence
- **Containerization:** Docker Compose setup for frontend and backend services

---

## Features Implemented

1. Daily activity logging with descriptions, categories, and timestamps
2. Gamification elements including points and badges
3. Analytics dashboard for viewing participation metrics
4. In-app notifications for engagement
5. Routing for navigation across key views

---

## Running the Application Locally

### Prerequisites
- Docker and Docker Compose installed

### Startup

1. Clone the repository
2. Run `docker-compose up --build` in the project root directory
3. Frontend is accessible at `http://localhost:3000`
4. Backend API at `http://localhost:8000`

---

## API Endpoints

- `POST /api/activities` - Log a new activity
- `GET /api/activities` - Get all activities
- `GET /api/analytics` - Get analytics data
- `...` (include other key endpoints as appropriate)

GraphQL endpoint available at `/graphql` for advanced queries and mutations.

---

## Docker Setup

- Frontend service listens on port 3000
- Backend service listens on port 8000
- PostgreSQL container for DB (configured in docker-compose.yml)

---

## Suggestions for Next Steps

- Implement AI assistant for activity suggestions and insights
- Add voice input for activity logging
- Enhance analytics with predictive modeling
- Add user feedback and reporting features
- Mobile UI optimization

---

For further assistance or questions, please contact the development team.
