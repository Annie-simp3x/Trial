# PulsePlay - Employee Extracurricular Activity Tracker

## Overview
PulsePlay is an AI-powered employee extracurricular activity tracker designed to help employees log their daily activities, track progress, and engage with gamified elements to promote wellness and work-life balance.

## Architecture
- **Frontend:** React-based SPA for user interaction and data visualization.
- **Backend:** Python FastAPI providing REST and GraphQL APIs for data management.
- **Database:** PostgreSQL for persistent storage of users, activities, and metrics.
- **Containerization:** Dockerized setup for easy deployment and environment consistency.

## Key Features
- Activity logging with multiple categories.
- Gamification: Points, badges, leaderboards.
- Analytics dashboard for personal insights.
- Notification system.
- Role-based authentication and authorization.

## Setup and Running Locally
### Prerequisites
- Docker and Docker Compose installed.

### Running with Docker Compose
1. Clone the repo.
2. Run `docker-compose up --build`.
3. Frontend available at `http://localhost:3000`.
4. Backend API endpoint at `http://localhost:8000`.

### Running Backend standalone
1. Navigate to backend directory.
2. Install dependencies with `pip install -r requirements.txt`.
3. Set environment variables (DB connection, secret keys).
4. Run `uvicorn main:app --reload`.

### Running Frontend standalone
1. Navigate to frontend directory.
2. Run `npm install`.
3. Run `npm start`.

## API Endpoints
Core REST and GraphQL endpoints support activity CRUD, user management, and analytics querying.
Refer to API docs in `/docs` endpoint of backend service.

## Docker
The application uses Docker Compose to orchestrate the frontend, backend, and database containers.
Configurations include environment variables set for DB access and ports.

## Next Steps and Enhancements
- Integrate AI assistant for personalized activity suggestions.
- Implement voice input for hands-free activity logging.
- Deepen analytics with predictive models.
- Enhance user interface with mobile responsiveness.

---
This document provides an introduction and guide to PulsePlay for easy deployment and further development.