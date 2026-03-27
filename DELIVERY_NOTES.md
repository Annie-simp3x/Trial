# PulsePlay - Employee Extracurricular Activity Tracker

## Overview
PulsePlay is an AI-powered employee extracurricular activity tracking application designed for personal activity logging, gamification, and analytics. The stack includes a React frontend, Python FastAPI backend, PostgreSQL database, and GraphQL API.

--- 

## System Architecture

- **Frontend:** React.js (TypeScript) Single Page Application
- **Backend:** Python FastAPI with REST and GraphQL endpoints
- **Database:** PostgreSQL for persistent storage
- **Containerization:** Docker containers for backend, frontend, and database

---

## Core Features

- Daily activity logging by employees
- Gamification elements (points, badges)
- Analytics dashboard showing user engagement
- Notification system for reminders
- Routing with React Router

---

## Setup & Running Locally

### Backend

1. Install dependencies

```bash
pip install -r requirements.txt
```

2. Run database migrations

```bash
alembic upgrade head
```

3. Start the FastAPI server

```bash
uvicorn main:app --reload
```

### Frontend

1. Install node modules

```bash
npm install
```

2. Start the React development server

```bash
npm start
```

---

## Docker

- Containers for frontend, backend, and database are defined in the `docker-compose.yml` file.
- Run all containers with:

```bash
docker-compose up --build
```

---

## API Endpoints

- The backend exposes REST endpoints for activities and user management.
- GraphQL API is available at `/graphql`.

---

## Next Steps & Enhancements

- AI Assistant integration for personalized insights and suggestions.
- Voice input support for logging activities.
- Advanced analytics and predictive modeling.
- Mobile-friendly UI enhancements.
- User feedback collection system.

---

For detailed developer documentation and testing instructions, please refer to the `/docs` folder in the repository.

Thank you for reviewing the PulsePlay project.