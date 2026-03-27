# PulsePlay - Employee Extracurricular Activity Tracker

## Overview
PulsePlay is an AI-powered employee extracurricular activity tracker designed to help users log daily activities, track participation, and engage with gamification features for personal and organizational growth.

## Technology Stack
- **Frontend:** React
- **Backend:** Python FastAPI
- **Database:** PostgreSQL
- **API:** GraphQL
- **Containerization:** Docker

## Core Features
- Daily activity logging for personal tracking
- Gamification elements (points, badges, leaderboards)
- Analytics dashboard with activity insights
- Notification system for engagement
- User authentication and authorization
- Fully containerized for easy deployment

## Running Locally
### Prerequisites
- Docker and Docker Compose installed

### Backend
1. Navigate to the backend directory.
2. Build and run the container:
   ```bash
   docker-compose up --build backend
   ```
3. The backend will be accessible at `http://localhost:8000`.

### Frontend
1. Navigate to the frontend directory.
2. Build and run the container:
   ```bash
   docker-compose up --build frontend
   ```
3. The frontend will be accessible at `http://localhost:3000`.

## API Endpoints
- **GraphQL API** at `/graphql` for querying and mutating activity data.
- RESTful endpoints for user authentication and notifications.

## Docker Setup
- Separate containers for frontend and backend.
- PostgreSQL runs as a containerized database.
- Docker Compose configuration orchestrates multi-container setup.

## Next Steps and Enhancements
- Implement AI assistant for personalized activity suggestions.
- Add voice input capabilities.
- Enhance analytics with predictive modeling.
- Collect user feedback and continuously improve UX.
- Optimize for mobile devices.

---
This documentation serves as a starting point for deployment and future development.
