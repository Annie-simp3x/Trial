# PulsePlay Employee Extracurricular Activity Tracker

## Overview
PulsePlay is an AI-powered Employee Extracurricular Activity Tracker designed to help employees log daily activities, view analytics, and engage with gamified features. This MVP includes a React frontend, FastAPI backend, PostgreSQL database, and GraphQL API, with containerization for easy deployment.

## System Architecture
- **Frontend:** React application for user interaction.
- **Backend:** Python FastAPI for API services and business logic.
- **Database:** PostgreSQL for data persistence.
- **API:** GraphQL API layer for flexible data querying.
- **Containerization:** Docker images for frontend and backend.

## Features
- Daily activity logging
- Gamification elements (points, badges, leaderboards)
- Basic analytics dashboard
- Notifications system
- User authentication & routing

## Getting Started
### Prerequisites
- Docker & Docker Compose
- Node.js and npm (for frontend development)
- Python 3.9+ (for backend development)

### Running Locally with Docker Compose
1. Clone repository
2. Build and start containers
```
docker-compose up --build
```
3. Access the frontend at `http://localhost:3000`
4. Backend API available at `http://localhost:8000`

### Running Frontend Locally
```
cd frontend
npm install
npm start
```

### Running Backend Locally
```
cd backend
pip install -r requirements.txt
uvicorn main:app --reload
```

## API Endpoints
- GraphQL endpoint at `/graphql`
- REST endpoints for authentication, activity logging, notifications

## Next Steps
- Implement AI assistant for activity recommendations
- Add voice input feature
- Extend analytics with predictive models
- Implement user feedback mechanism

---

For detailed developer guidance, please refer to the inline code comments and project documentation files.