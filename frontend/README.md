# PlacementGenie Frontend

React 19 + TypeScript + Vite frontend for the PlacementGenie backend.

## Requirements

- Node.js 20+ recommended
- npm 10+
- PlacementGenie backend running at `http://127.0.0.1:8000`

## Setup

```powershell
cd frontend
npm install
Copy-Item .env.example .env
npm run build
npm run dev
```

The default API base is:

```text
http://127.0.0.1:8000/api/v1
```

Set `VITE_API_BASE_URL` in `.env` if your backend uses another address.

## Frontend capabilities

- Login and registration
- Authenticated dashboard
- Resume upload and resume selection
- Resume skills and structured profile views
- Job-description creation and listing
- ATS matching and skill-gap analysis
- Learning roadmap display
- Career recommendations
- Interview question generation and answer evaluation
- Placement-readiness calculation
- Resume analytics and version history
- Settings page with account/session information, backend connection check, and local interface preferences

The frontend intentionally uses the existing backend API as the source of truth. No backend behavior is duplicated in the browser.
