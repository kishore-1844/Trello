# AI-Powered Trello Task Management System

An intelligent task management application built using Flask and Supabase PostgreSQL. The system helps users organize projects, manage boards, collaborate with members, track tasks, and monitor task activities from a centralized dashboard.

The application also incorporates AI-based task deadline and workload prediction to support better task planning and productivity.

## Features

- **User Authentication** — Secure user registration and login.
- **Board Management** — Create, view, and manage multiple project boards.
- **Board Members** — Add and manage members associated with boards.
- **Task Management** — Create, update, assign, and organize tasks.
- **Task History** — Maintain records of task-related activities and changes.
- **AI-Based Prediction** — Analyze task information to support deadline and workload prediction.
- **Dashboard** — View and manage project activities in one place.
- **Supabase PostgreSQL** — Store application data in a cloud-hosted PostgreSQL database.
- **Persistent Storage** — Keep user, board, task, and activity information in the database.

## Tech Stack

| Part | Technology |
|---|---|
| Backend | Python, Flask |
| Frontend | HTML, CSS, JavaScript |
| Database | Supabase PostgreSQL |
| Database Connection | Psycopg |
| Configuration | Python Dotenv |
| AI / Prediction | Python, Machine Learning |
| Development Environment | Visual Studio Code |
| Version Control | Git and GitHub |
| Deployment | Render |

## Architecture

The application follows a Flask-based architecture connected to Supabase PostgreSQL.

```text
        User Interface
      (HTML, CSS, JavaScript)
                |
                |
          Flask Backend
                |
       -------------------
       |        |        |
    Auth    Boards    Tasks
       |        |        |
       -------------------
                |
         Task Management
                |
       AI-Based Prediction
                |
         Task History
                |
                |
       Supabase PostgreSQL
                |
       -------------------
       |        |        |
     Users    Boards    Tasks
       |
   Board Members
       |
   Task History
```

## Database

The application uses **Supabase PostgreSQL** as its primary database.

Database tables are created automatically when the application starts.

### Database Schema

| Table | Description |
|---|---|
| `users` | Stores registered user information and authentication-related data. |
| `boards` | Stores project boards created by users. |
| `board_members` | Maintains the relationship between boards and their members. |
| `tasks` | Stores tasks and their associated information. |
| `task_history` | Maintains records of task activities and changes. |

**Database Provider:** Supabase

**Database Engine:** PostgreSQL 17

**Connection:** PostgreSQL Session Pooler

## Requirements

- Python 3
- Visual Studio Code
- Git
- Supabase account
- Supabase PostgreSQL database
- Internet connection for cloud database access

## Installation

### 1. Clone the Repository

Clone the project from GitHub and open the project folder in Visual Studio Code.

Repository: https://github.com/kishore-1844/Trello

### 2. Create a Virtual Environment

Create and activate a Python virtual environment using PowerShell.

### 3. Install Dependencies

Install the required Python packages listed in `requirements.txt`.

### 4. Configure Supabase

Create a project in Supabase and configure the PostgreSQL database.

The application uses the Supabase Session Pooler connection details to connect to PostgreSQL.

Create a `.env` file in the project directory using `.env.example` as a reference.

Configure the following environment variables:

| Variable | Purpose |
|---|---|
| `DATABASE_URL` | Supabase PostgreSQL connection string |
| `TRELLO_SECRET_KEY` | Flask application secret key |

**Important:** Keep your `.env` file private. Never upload database credentials or secret keys to GitHub.

## Run the Application

Start the Flask application from Visual Studio Code using the project's Python entry point.

Once the application starts, open the following address in your browser:

[http://127.0.0.1:5000/](https://trello-1-nnhl.onrender.com)

The application initializes the required PostgreSQL tables automatically on startup.

## Configuration

Application configuration is managed through environment variables.

- `DATABASE_URL` configures the Supabase PostgreSQL connection.
- `TRELLO_SECRET_KEY` is used for Flask session security.
- Database credentials are maintained separately from the source code using `.env`.

## Database Migration

The project was initially developed using SQLite and subsequently connected to Supabase PostgreSQL.

The PostgreSQL version uses the five database tables listed above.

**Note:** Existing SQLite records are not automatically transferred to Supabase. Keep a backup of the original `instance/trello.db` file before performing any data migration.

## Deployment

The project repository is maintained on GitHub.

GitHub Repository: https://github.com/kishore-1844/Trello

The application can be configured for deployment using Render with the required Python dependencies, environment variables, and Flask application entry point.

Supabase PostgreSQL is used as the database for the deployed application.

## Project Structure

The project is organized into the following main components:

- **Application Entry Point** — Starts the Flask application.
- **Authentication** — Handles user registration and login.
- **Database Layer** — Manages the Supabase PostgreSQL connection and database operations.
- **Board Management** — Handles board creation and board members.
- **Task Management** — Handles task creation, updates, and organization.
- **Task History** — Maintains task activity records.
- **AI Prediction** — Supports task deadline and workload prediction.
- **Templates** — Contains the application's HTML pages.
- **Static Files** — Contains CSS, JavaScript, and frontend resources.
- **Configuration** — Manages environment variables and application settings.

## About

AI-Powered Trello Task Management System is a capstone project designed to improve project organization and productivity through task management, team collaboration, database integration, and AI-based prediction.

**Developed using:** Python, Flask, Supabase PostgreSQL, HTML, CSS, and JavaScript.

**Repository:** https://github.com/kishore-1844/Trello
