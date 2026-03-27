# PulsePlay - Employee Extracurricular Activity Tracker

## Overview
PulsePlay is an AI-powered Employee Extracurricular Activity Tracker designed to help employees log daily activities, engage in gamification, and gain insights into their personal and team achievements. It features a React frontend, Python FastAPI backend, PostgreSQL database, and GraphQL API.

---

## Architecture
- **Frontend:** React.js for UI and user interaction.
- **Backend:** FastAPI (Python) handling REST and GraphQL APIs.
- **Database:** PostgreSQL storing user data and activity logs.
- **Containerization:** Dockerized setup for both frontend and backend for easy deployment.

---

## Key Features
- Log daily extracurricular activities with categorization.
- Gamification elements: points, badges, leaderboards.
- Analytics dashboard for personal and team activity insights.
- Notifications and reminders for activity logging.
- GraphQL API for flexible data querying.

---

## Getting Started
### Prerequisites
- Docker and Docker Compose installed
- Node.js (for frontend development)
- Python 3.8+ environment

### Running Locally
#### Backend
1. Create a Python virtual environment and activate it.
2. Install dependencies:
   ```
   pip install -r requirements.txt
   ```
3. Configure PostgreSQL and update connection settings.
4. Run the FastAPI backend:
   ```
   uvicorn app.main:app --reload
   ```

#### Frontend
1. Navigate to the frontend directory.
2. Install dependencies:
   ```
   npm install
   ```
3. Start the React development server:
   ```
   npm start
   ```

---

## Using Docker
Run the entire system with Docker Compose:
```bash
docker-compose up --build
```

---

## API Documentation
- REST endpoints for activity CRUD operations.
- GraphQL endpoint available at `/graphql`.
- Authentication and authorization handled via JWT tokens.

---

## Next Steps
- Implement AI assistant for activity insights and suggestions.
- Add voice input for hands-free activity logging.
- Enhance analytics with predictive models.
- Mobile optimization for better user experience.

---

## Contact
For questions or contributions, please contact the development team.
