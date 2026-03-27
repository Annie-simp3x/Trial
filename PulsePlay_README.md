# PulsePlay - Employee Extracurricular Activity Tracker

## Overview
PulsePlay is an AI-powered employee extracurricular activity tracking application designed for personal progress monitoring, motivation, and social engagement within organizations.

## Architecture
- **Frontend**: React-based SPA for user interface.
- **Backend**: Python FastAPI service handling authentication, data processing, and API exposure.
- **Database**: PostgreSQL for storing activities, user data, and analytics.
- **API**: RESTful with GraphQL extensions for flexible data querying.
- **Containerization**: Docker containers for backend and frontend ensure consistent deployment.

## Key Features
- User activity logging with category tagging and timestamps.
- Gamification elements such as points and badges.
- Analytics and reports for personal tracking.
- Notifications system for reminders and social interactions.
- Routing and navigation with React Router.

---

## Setup and Installation

### Prerequisites
- Docker and Docker Compose installed.
- Node.js and npm for frontend development (optional if using Docker).
- Python 3.9+ for backend development (optional if using Docker).

### Running with Docker
1. Clone the repository.
2. Navigate to the project root.
3. Run `docker-compose up --build` to build and start backend and frontend containers.
4. Access frontend at `http://localhost:3000`.
5. Backend API available at `http://localhost:8000`.

### Running Locally Without Docker

#### Backend
1. Navigate to backend directory.
2. Create and activate a virtual environment.
3. Run `pip install -r requirements.txt`.
4. Set environment variables or use `.env` file.
5. Run the backend server: `uvicorn main:app --reload`.

#### Frontend
1. Navigate to frontend directory.
2. Run `npm install`.
3. Run `npm start` to launch dev server.

---

## API Documentation
- The backend supports REST endpoints documented via OpenAPI at `/docs`.
- Key endpoints include user auth, activity CRUD, analytics retrieval.

## Next Steps and Enhancements
- Integrate AI assistant for activity suggestions and insights.
- Add voice input support for activity logging.
- Enhance analytics with predictive and ML capabilities.
- Implement mobile responsive improvements.
- Add user feedback collection features.

---

## Contact
For issues or contributions, please contact the project maintainers.

---

This document provides a high-level overview and instructions to get started with PulsePlay.
