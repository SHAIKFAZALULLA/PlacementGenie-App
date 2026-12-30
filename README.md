# PlacementGenie — AI Career & Placement Assistant

> **A full-stack AI-powered career and placement management platform for students.**

PlacementGenie helps students transform their resume and career information into actionable placement preparation insights. It combines resume intelligence, ATS analysis, skill-gap detection, career recommendations, interview preparation, placement readiness, and analytics into a single professional dashboard.

---

## 📌 Project Overview

Students often struggle to understand:

* Whether their resume is ATS-friendly
* Which skills they are missing for a target job
* Which career roles best match their profile
* How prepared they are for interviews
* What they should learn next
* How their resume and skills are improving over time

**PlacementGenie** addresses these problems through a centralized web application that analyzes a student's profile and provides structured career guidance.

The system provides a complete workflow:

```text
Student
   │
   ▼
Register / Login
   │
   ▼
Create Professional Profile
   │
   ▼
Upload Resume
   │
   ▼
Resume Intelligence
   │
   ├── Skills
   ├── Education
   ├── Experience
   ├── Projects
   └── Resume Sections
   │
   ▼
Target Job
   │
   ▼
ATS Analysis
   │
   ▼
Skill Gap Analysis
   │
   ▼
Learning Roadmap
   │
   ▼
Career Recommendations
   │
   ▼
Interview Preparation
   │
   ▼
Placement Readiness
   │
   ▼
Analytics & Progress
```

---

# ✨ Features

## 🔐 Authentication & Security

* User registration
* Secure login
* JWT-based authentication
* Password hashing using Argon2
* Protected API endpoints
* User-specific data isolation

---

## 👤 Professional Profile

Students can maintain their professional profile including:

* Full name
* Professional headline
* Location
* Phone number
* College / university
* Degree
* Specialization
* Graduation year
* GitHub
* LinkedIn
* Portfolio
* Professional bio

Profile information can be updated directly from the Settings page.

---

## 📄 Resume Intelligence

Upload and analyze resumes in supported formats.

### Supported formats

* PDF
* DOCX

The system extracts and processes:

* Resume text
* Resume sections
* Skills
* Education
* Experience
* Projects
* Evidence associated with skills
* Skill confidence

Resume versions are stored independently so students can track improvements over time.

---

## 🎯 ATS Analysis

PlacementGenie evaluates a resume against a target job description.

The ATS module provides:

* Overall ATS score
* Required skill coverage
* Preferred skill coverage
* Matched skills
* Missing skills
* Skill evidence
* Match analysis

This allows students to understand how closely their resume matches a specific job.

---

## 🧩 Skill Gap Analysis

The skill-gap engine compares the student's current capabilities against the requirements of a target role.

It identifies:

* Existing skills
* Missing skills
* Skill priorities
* Confidence levels
* Evidence supporting extracted skills

This gives students a practical understanding of what they need to improve.

---

## 📚 Learning Roadmap

Based on identified skill gaps, PlacementGenie generates a structured learning roadmap.

The roadmap helps students prioritize:

1. High-priority missing skills
2. Medium-priority skills
3. Supporting skills
4. Recommended learning sequence

---

## 💼 Career Recommendations

The career recommendation engine analyzes the student's profile and skills to identify suitable career paths.

Recommendations include:

* Career role
* Skill alignment
* Matching skills
* Missing skills
* Confidence / fit information
* Role-specific guidance

---

## 🎤 Interview Preparation

The Interview Studio provides role-focused interview preparation.

Features include:

* Interview question generation
* Question categories
* Difficulty levels
* Practice workflow
* Answer evaluation
* Strength identification
* Improvement suggestions
* Recommendations

---

## 📊 Placement Readiness

PlacementGenie calculates an overall placement-readiness assessment using multiple signals.

The readiness analysis considers:

* Resume quality
* Skill confidence
* Interview performance
* Target-job match

Students receive:

* Overall readiness
* Individual readiness dimensions
* Strengths
* Focus areas
* Actionable preparation guidance

---

## 📈 Analytics

The analytics module provides visibility into career progress.

It includes:

* Resume metrics
* Skill confidence
* Resume-version progression
* Historical resume data
* ATS-related signals
* Dashboard-level career metrics

Students can use analytics to understand whether their profile is improving over time.

---

# 🖥️ Professional Dashboard

The frontend provides a professional career-management workspace.

### Main areas

* Dashboard
* Resume Intelligence
* Job Targets
* ATS & Skill Gaps
* Learning Roadmap
* Career Recommendations
* Interview Studio
* Placement Readiness
* Analytics
* Settings

The dashboard is responsive and designed for desktop, tablet, and mobile screen sizes.

---

# 🎨 Appearance

PlacementGenie supports two dashboard themes:

### ☀️ Day Theme

A clean light interface designed for normal daytime use.

### 🌙 Night Theme

A professional dark interface designed for low-light environments.

The selected theme is persisted locally and remains active after refreshing the application.

---

# 🏗️ Technology Stack

## Frontend

* React 19
* TypeScript
* Vite
* HTML5
* CSS3

## Backend

* Python 3.12
* FastAPI
* Pydantic
* Pydantic Settings
* SQLAlchemy 2
* Alembic
* JWT authentication
* Argon2 password hashing

## Database

* PostgreSQL
* SQLite for isolated automated tests

## Resume Processing

* PDF text extraction
* DOCX text extraction
* Structured resume extraction
* Canonical skill catalog
* Skill evidence and confidence processing

---

# 📁 Project Structure

```text
PlacementGenie App/
│
├── backend/
│   │
│   ├── app/
│   │   ├── api/
│   │   │   ├── dependencies.py
│   │   │   └── routes/
│   │   │
│   │   ├── core/
│   │   │   ├── config.py
│   │   │   └── security.py
│   │   │
│   │   ├── data/
│   │   │   ├── career_profiles.py
│   │   │   └── interview_questions.py
│   │   │
│   │   ├── db/
│   │   │
│   │   ├── models/
│   │   │
│   │   ├── schemas/
│   │   │
│   │   └── services/
│   │
│   ├── alembic/
│   ├── tests/
│   ├── uploads/
│   ├── .env.example
│   └── requirements.txt
│
├── frontend/
│   │
│   ├── src/
│   │   ├── api/
│   │   ├── types/
│   │   ├── App.tsx
│   │   ├── main.tsx
│   │   └── styles.css
│   │
│   ├── public/
│   ├── .env.example
│   ├── package.json
│   ├── tsconfig.json
│   └── vite.config.ts
│
├── .gitignore
└── README.md
```

---

# ⚙️ Prerequisites

Install the following software before running PlacementGenie:

* Python **3.12.x**
* Node.js **18+**
* npm
* Git
* PostgreSQL

Verify the installations:

```powershell
python --version
node --version
npm --version
git --version
psql --version
```

Example:

```text
Python 3.12.x
Node.js 20.x or newer
npm 10.x or newer
Git 2.x
PostgreSQL 16+ / compatible PostgreSQL installation
```

---

# 🚀 Installation

## 1. Clone the repository

```powershell
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd "PlacementGenie App"
```

If you already have the project locally, simply open the project directory.

---

# 🔧 Backend Setup

## 2. Open the backend

```powershell
cd backend
```

---

## 3. Create a Python virtual environment

```powershell
python -m venv .venv
```

Activate it on Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, you can run:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

Then:

```powershell
.\.venv\Scripts\Activate.ps1
```

---

## 4. Install Python dependencies

```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

---

# 🗄️ Database Configuration

PlacementGenie uses PostgreSQL for normal development.

Create a PostgreSQL database, then configure the backend environment.

Copy the example environment file:

```powershell
Copy-Item .env.example .env
```

Open it:

```powershell
notepad .env
```

Configure the required values.

Example:

```env
DATABASE_URL=postgresql+psycopg://USERNAME:PASSWORD@HOST:5432/DATABASE_NAME

JWT_SECRET_KEY=your-long-random-secret-key

FRONTEND_ORIGINS=http://localhost:5173,http://127.0.0.1:5173

UPLOAD_DIR=uploads
MAX_UPLOAD_SIZE_MB=10
```

### Important

Never commit `.env` to Git.

The repository should contain:

```text
.env.example
```

but not:

```text
.env
```

---

# 🧱 Run Database Migrations

From the `backend` directory:

```powershell
alembic upgrade head
```

Check the migration state:

```powershell
alembic current
```

Check migration heads:

```powershell
alembic heads
```

---

# ▶️ Start the Backend

From:

```text
PlacementGenie App/backend
```

run:

```powershell
uvicorn app.main:app --reload
```

The API should be available at:

```text
http://127.0.0.1:8000
```

FastAPI documentation:

```text
http://127.0.0.1:8000/docs
```

OpenAPI specification:

```text
http://127.0.0.1:8000/openapi.json
```

---

# ❤️ Backend Health

The backend exposes:

```text
GET /api/v1/health
```

You can verify it through the browser or API client.

Expected response structure:

```json
{
  "status": "ok",
  "service": "PlacementGenie API",
  "database": "ok"
}
```

---

# 🧪 Backend Testing

Make sure the virtual environment is active.

From the `backend` directory:

```powershell
pytest
```

For a clean pytest cache:

```powershell
pytest --cache-clear
```

For more detailed output:

```powershell
pytest -v
```

Run a specific test file:

```powershell
pytest tests/test_auth_api.py -v
```

Run resume tests:

```powershell
pytest tests/test_resume_api.py -v
```

Run settings tests:

```powershell
pytest tests/test_settings_api.py -v
```

---

# 🧹 Backend Validation

Compile the backend source:

```powershell
python -m compileall app tests
```

Check Alembic:

```powershell
alembic current
alembic heads
```

The project should have a single final migration head.

---

# 💻 Frontend Setup

Open a second PowerShell terminal.

From the project root:

```powershell
cd frontend
```

Install dependencies:

```powershell
npm install
```

---

# 🌐 Frontend Environment

Create the frontend environment file:

```powershell
Copy-Item .env.example .env
```

The default configuration should point to:

```env
VITE_API_BASE_URL=http://127.0.0.1:8000/api/v1
```

If your backend runs on another host or port, update the value accordingly.

---

# ▶️ Start the Frontend

From:

```text
PlacementGenie App/frontend
```

run:

```powershell
npm run dev
```

Vite will provide a local URL, normally:

```text
http://localhost:5173
```

Open that URL in your browser.

---

# 🏗️ Production Frontend Build

Before deploying the frontend:

```powershell
npm run build
```

The generated production files will be placed in:

```text
frontend/dist/
```

Preview the production build locally:

```powershell
npm run preview
```

---

# 🔄 Complete Development Workflow

For normal development, use two terminals.

### Terminal 1 — Backend

```powershell
cd "PlacementGenie App\backend"

.\.venv\Scripts\Activate.ps1

uvicorn app.main:app --reload
```

### Terminal 2 — Frontend

```powershell
cd "PlacementGenie App\frontend"

npm run dev
```

Then open the frontend in your browser.

---

# 🧪 Complete Application Test Flow

After starting both applications, test the application in this order.

## 1. Authentication

* Open the frontend
* Create an account
* Log in
* Confirm that protected dashboard functionality is accessible

## 2. Profile

Open:

```text
Settings
```

Update:

* Name
* College
* Degree
* Specialization
* Graduation year
* Professional links
* Bio

Save the profile and refresh the page to confirm persistence.

## 3. Theme

From Settings:

* Select **Day**
* Confirm the interface changes to the light theme
* Select **Night**
* Confirm the interface changes to the dark theme
* Refresh the browser
* Confirm the selected theme remains active

## 4. Resume

* Upload a PDF or DOCX resume
* Confirm the resume appears in the resume library
* Open the resume
* Verify extracted information

Check:

* Skills
* Education
* Experience
* Projects
* Sections

## 5. Job Target

Create a target job description.

Verify:

* Job title
* Company
* Description
* Required skills
* Preferred skills

## 6. ATS

Run ATS analysis against the selected resume and target job.

Verify:

* ATS score
* Matched skills
* Missing skills
* Required coverage
* Preferred coverage

## 7. Skill Gap

Run skill-gap analysis.

Verify:

* Existing skills
* Missing skills
* Priority
* Confidence

## 8. Learning Roadmap

Open the roadmap generated from the skill gaps.

Verify that the recommended learning sequence is displayed correctly.

## 9. Career Recommendations

Open career recommendations.

Verify that suitable career roles are displayed based on the resume profile.

## 10. Interview Studio

Generate interview questions.

Test:

* Different categories
* Difficulty levels
* Answer submission
* Answer evaluation

Verify:

* Strengths
* Improvements
* Recommendation

## 11. Placement Readiness

Run readiness analysis.

Verify:

* Overall readiness
* Resume signal
* Skill signal
* Interview signal
* Job-match signal
* Strengths
* Focus areas

## 12. Analytics

Open Analytics.

Verify:

* Resume metrics
* Skill information
* Version history
* Progress information

## 13. Logout

Sign out and verify that protected dashboard content is no longer accessible without authentication.

---

# 🔌 API Architecture

The backend is organized under:

```text
/api/v1
```

Major API areas include:

```text
/api/v1/health

/api/v1/auth
/api/v1/users
/api/v1/profile

/api/v1/resumes

/api/v1/job-descriptions

/api/v1/ats

/api/v1/skill-gaps

/api/v1/career

/api/v1/interview

/api/v1/readiness

/api/v1/analytics
```

The frontend communicates with these endpoints through the centralized API client.

---

# 🔐 Security Considerations

PlacementGenie follows several basic application-security practices:

* Passwords are not stored as plaintext
* Passwords are hashed using Argon2
* Authentication uses signed JWT access tokens
* Protected routes require authentication
* User-owned data is scoped to the authenticated user
* Environment secrets are stored outside source control
* Uploaded files are validated
* Upload filenames use generated identifiers
* Upload size limits are enforced
* PDF/DOCX file validation is performed before processing

For production deployment, additional infrastructure security should be configured at the hosting layer, including HTTPS, secure secret management, database access restrictions, backups, monitoring, and appropriate rate limiting.

---

# 🗃️ Database

The primary application database is PostgreSQL.

Core entities include:

```text
users
profiles
resumes
resume_versions
resume_skills
resume_education
resume_experience
resume_projects
skills
job_descriptions
job_required_skills
```

Database schema changes are managed using Alembic.

Typical migration commands:

```powershell
alembic upgrade head
```

Create a migration when making intentional schema changes:

```powershell
alembic revision --autogenerate -m "describe change"
```

Then review the generated migration before applying it.

---

# 🧠 Application Architecture

PlacementGenie follows a layered backend architecture.

```text
Frontend
   │
   ▼
FastAPI Routes
   │
   ▼
Schemas / Validation
   │
   ▼
Application Services
   │
   ▼
SQLAlchemy Models
   │
   ▼
PostgreSQL
```

The service layer contains the core application logic for:

* Resume processing
* Skill extraction
* Resume structuring
* ATS matching
* Skill-gap analysis
* Learning roadmaps
* Career recommendations
* Interview preparation
* Interview evaluation
* Placement readiness
* Analytics

This separation makes the system easier to test and maintain.

---

# 📱 Responsive Design

The frontend is designed for:

* Desktop
* Laptop
* Tablet
* Mobile

The navigation automatically adapts to smaller screens while preserving access to the complete application workflow.

---

# 🧰 Useful Development Commands

## Backend

```powershell
# Activate environment
.\.venv\Scripts\Activate.ps1

# Start server
uvicorn app.main:app --reload

# Run tests
pytest

# Run tests without cache
pytest --cache-clear

# Verbose tests
pytest -v

# Compile Python
python -m compileall app tests

# Database migration
alembic upgrade head

# Current migration
alembic current

# Migration heads
alembic heads
```

## Frontend

```powershell
# Install dependencies
npm install

# Start development server
npm run dev

# Production build
npm run build

# Preview production build
npm run preview
```

---

# 🐛 Troubleshooting

## Backend says `database_url` is required

Make sure `backend/.env` exists and contains:

```env
DATABASE_URL=...
```

Do not use `.env.example` as the actual runtime configuration.

---

## Backend says `jwt_secret_key` is required

Make sure:

```env
JWT_SECRET_KEY=...
```

exists in:

```text
backend/.env
```

---

## PostgreSQL connection fails

Check:

* PostgreSQL is running
* Database exists
* Username is correct
* Password is correct
* Host is correct
* Port is correct
* `DATABASE_URL` is correctly formatted

---

## Frontend cannot connect to backend

Check that the backend is running:

```powershell
uvicorn app.main:app --reload
```

Then verify:

```env
VITE_API_BASE_URL=http://127.0.0.1:8000/api/v1
```

Restart the Vite development server after changing `.env`.

---

## `npm run build` fails

First install dependencies:

```powershell
npm install
```

Then:

```powershell
npm run build
```

If TypeScript reports an error, fix the reported source file rather than disabling TypeScript checks.

---

## Resume upload fails

Verify:

* The file is PDF or DOCX
* The file is within the configured upload-size limit
* The backend is running
* The upload directory is writable

---

# 🚢 Deployment Considerations

For a production deployment, use:

```text
Frontend
   │
   ▼
HTTPS / Reverse Proxy
   │
   ├──────────────► React/Vite application
   │
   └──────────────► FastAPI API
                         │
                         ▼
                     PostgreSQL
```

Recommended production practices:

* HTTPS everywhere
* Production PostgreSQL
* Strong JWT secret
* Environment-based configuration
* Secure secret storage
* Database backups
* Restricted database access
* Application logging
* Error monitoring
* API rate limiting
* Proper CORS configuration
* Production ASGI server configuration
* Secure file storage for uploaded resumes

---

# 🎓 Academic Project Information

**Project Name:** PlacementGenie — AI Career & Placement Assistant

**Project Type:** B.Tech Final-Year Project

**Domain:**

```text
Artificial Intelligence
+
Career Guidance
+
Natural Language Processing
+
Web Application Development
```

### Primary Objective

To develop a centralized intelligent platform that helps students analyze their resumes, identify career opportunities, understand job-specific skill gaps, prepare for interviews, and measure their overall placement readiness.

---

# 📌 Key Modules

| Module                | Purpose                                |
| --------------------- | -------------------------------------- |
| Authentication        | Secure user access                     |
| Professional Profile  | Manage career information              |
| Resume Intelligence   | Extract and analyze resume data        |
| Job Targets           | Store target job descriptions          |
| ATS Analysis          | Measure resume-job alignment           |
| Skill Gap             | Identify missing skills                |
| Learning Roadmap      | Prioritize skill development           |
| Career Recommendation | Suggest suitable roles                 |
| Interview Studio      | Prepare and evaluate answers           |
| Placement Readiness   | Measure overall preparedness           |
| Analytics             | Track profile progress                 |
| Settings              | Manage account, profile and appearance |

---

# 🔭 Future Enhancements

Possible future improvements include:

* AI-generated resume improvement suggestions
* Resume builder
* Cover-letter generation
* Job-board integrations
* Company-specific preparation
* Advanced interview simulation
* Voice-based interview practice
* Personalized learning-resource integrations
* Email notifications
* Placement-drive management
* Recruiter/admin dashboard
* Advanced recommendation models
* Cloud object storage for resumes
* Production monitoring and observability

---

# 🤝 Contribution

If this project is extended by other developers:

1. Create a feature branch.
2. Make the change.
3. Add or update tests.
4. Run backend tests.
5. Run the frontend production build.
6. Review the change.
7. Open a pull request.

Example:

```powershell
git checkout -b feature/your-feature
```

After making changes:

```powershell
git status
git add .
git commit -m "Add your feature"
git push origin feature/your-feature
```

---

# 📜 License

This project is intended as an academic B.Tech final-year project.

If you intend to publish or distribute the project commercially, add an appropriate open-source or proprietary license to the repository.

---

# 👨‍💻 Project

**PlacementGenie**

**AI Career & Placement Assistant**

Built as a full-stack B.Tech final-year project combining:

```text
React + TypeScript
        │
        ▼
     FastAPI
        │
        ▼
   SQLAlchemy
        │
        ▼
   PostgreSQL
```

---

## ⭐ Final Application Workflow

```text
                 PLACEMENTGENIE
                       │
                       ▼
              ┌─────────────────┐
              │ Authentication  │
              └────────┬────────┘
                       ▼
              ┌─────────────────┐
              │ Profile Setup   │
              └────────┬────────┘
                       ▼
              ┌─────────────────┐
              │ Resume Upload   │
              └────────┬────────┘
                       ▼
              ┌─────────────────┐
              │ Resume Analysis │
              └────────┬────────┘
                       ▼
              ┌─────────────────┐
              │ Target Job      │
              └────────┬────────┘
                       ▼
              ┌─────────────────┐
              │ ATS Analysis    │
              └────────┬────────┘
                       ▼
              ┌─────────────────┐
              │ Skill Gap       │
              └────────┬────────┘
                       ▼
              ┌─────────────────┐
              │ Learning Path   │
              └────────┬────────┘
                       ▼
              ┌─────────────────┐
              │ Career Match    │
              └────────┬────────┘
                       ▼
              ┌─────────────────┐
              │ Interview Prep  │
              └────────┬────────┘
                       ▼
              ┌─────────────────┐
              │ Readiness       │
              └────────┬────────┘
                       ▼
              ┌─────────────────┐
              │ Analytics       │
              └─────────────────┘
```

**PlacementGenie turns a student's resume and career profile into a structured, measurable placement-preparation journey.**
## Deploy on Vercel

The repository root is the Vercel project root. The root `pyproject.toml` selects the FastAPI entrypoint and builds the Vite frontend; `main.py` exposes the API and serves the generated frontend from the same domain.

Before the first deployment:

1. Import this repository into Vercel with the repository root as the project root.
2. Add the following production environment variables in Vercel Project Settings:
   - `DATABASE_URL`: a reachable PostgreSQL URL using `postgresql+psycopg://...`.
   - `JWT_SECRET_KEY`: a fresh, long random secret. Do not reuse a value from a checked-in example file.
   - `FRONTEND_ORIGINS`: optional; Vercel production and deployment URLs are added automatically for CORS.
3. Run the Alembic migrations against the production database from `backend/` before serving traffic: `alembic upgrade head`.
4. Deploy from Vercel or run `vercel deploy --prod` after linking the project.

Vercel functions have temporary local storage. Resume uploads use `/tmp` there for extraction, while extracted resume data is stored in PostgreSQL. Configure durable object storage before adding features that need to read the original uploaded files after the upload request.

For local builds, the frontend still uses `http://127.0.0.1:8000/api/v1`; production builds default to the same-origin `/api/v1` endpoint.
