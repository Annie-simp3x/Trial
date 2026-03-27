# PulsePlay - Employee Extracurricular Activity Tracker

PulsePlay is an AI-powered activity tracking and gamification app designed to help employees log and engage with their extracurricular activities for personal tracking and team building.

---

## Architecture Overview

- **Frontend:** React-based web app providing UI for activity logging, gamification dashboard, analytics, and notifications.
- **Backend:** Python FastAPI REST and GraphQL API handling user data, activity management, and analytics processing.
- **Database:** PostgreSQL storing users, activities, logs, and game stats.
- **Containerization:** Docker is used to containerize both frontend and backend for easy deployment.

---

## Features Implemented

- Employee activity logging with category tagging
- Gamification elements: points, badges, leaderboards
- Activity analytics and reporting interfaces
- Real-time notifications and reminders
- GraphQL API endpoint for advanced queries
- Secure authentication and session management

---

## Getting Started

### Prerequisites

- Docker and Docker Compose installed
- Node.js and npm (for frontend development)
- Python 3.8+ (for backend development if running locally)

### Running the Application

#### Using Docker Compose

```bash
# From the root project directory

docker-compose up --build
```

This will launch the backend API and frontend web app services.

#### Running Locally Without Docker

##### Backend
```bash
cd backend
pip install -r requirements.txt
uvicorn main:app --reload
```

##### Frontend
```bash
cd frontend
npm install
npm start
```

Open the frontend at `http://localhost:3000`.

---

## API Endpoints

- REST and GraphQL endpoints available on the backend at `/api` and `/graphql` respectively.
- Authentication required for protected routes.
- Refer to the API documentation for full specification.

---

## Next Steps & Enhancements

- Integrate AI assistant for proactive insights and suggestions.
- Add voice input features for activity logging.
- Enhance analytics with predictive models.
- Implement user feedback and admin dashboards.
- Optimize for mobile responsiveness.

---

## Contact & Contribution

For issues, features, or contributions, open issues or pull requests on the repository.

---

Thank you for using PulsePlay!
