# CodeLeague

A competitive LeetCode progress tracking platform that allows friends to track, compare and improve their problem-solving performance.

## Planned Features

- Daily problem-solving tracker
- Friends leaderboard
- Weekly and monthly rankings
- Difficulty-wise statistics
- Coding streaks
- Performance visualization
- Private friend groups

## Technology Stack

### Frontend (Planned)
- React.js
- Tailwind CSS

### Backend
- Python
- FastAPI
- Uvicorn
- Requests

### Database (Planned)
- MySQL

### Data Source
- LeetCode GraphQL API

### Testing
- Pytest
- HTTPX
- FastAPI TestClient

### Version Control
- Git
- GitHub

## Current Features

- Retrieve LeetCode profile statistics
- Track daily accepted questions in IST
- Prevent duplicate daily question counting
- Track multiple LeetCode users
- Accept usernames dynamically
- Generate a ranked terminal leaderboard
- Structured and reusable backend functions
- HTTP and GraphQL error handling
- Network failure and timeout handling
- Invalid username handling
- FastAPI REST API foundation
- Dynamic path parameters
- Query parameters with default values
- Automatic input type validation
- Interactive API documentation using Swagger UI
- Automated unit and API testing
- Python dependency management

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | API welcome message |
| GET | `/health` | Backend health check |
| GET | `/user/{username}` | User statistics endpoint (placeholder) |
| GET | `/leaderboard` | Leaderboard endpoint (placeholder) |

## API Documentation

FastAPI automatically generates interactive API documentation.

- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/ArthParashar/CodeLeague.git
cd CodeLeague
```

### 2. Navigate to the backend directory

```bash
cd backend
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

Linux/macOS:

```bash
source venv/bin/activate
```

### 5. Install dependencies

```bash
python -m pip install -r requirements.txt
```

## Running the Project

### Run the LeetCode tracker

```bash
python leetcode.py
```

### Run the terminal leaderboard

```bash
python friends.py
```

### Start the backend server

```bash
python -m uvicorn main:app --reload
```

The development server will be available at:

http://127.0.0.1:8000

## Automated Testing

CodeLeague uses pytest to verify backend functionality and prevent regressions during development.

### Unit Test Coverage

- Profile statistics extraction
- Daily accepted submission tracking
- Duplicate submission prevention
- Previous-day submission filtering
- Network connection failure handling
- Request timeout handling
- Invalid username handling

### API Test Coverage

- Home endpoint
- Health check endpoint
- Dynamic user endpoint
- Default leaderboard parameters
- Custom leaderboard parameters
- Invalid query parameter handling
- Nonexistent endpoint handling

### Running Tests

From the backend directory:

```bash
python -m pytest -v
```

### Current Test Status

| Test Category | Total | Passed |
|---------------|-------|--------|
| Unit Tests | 7 | 7 |
| API Tests | 7 | 7 |
| Total | 14 | 14 |

**Test pass rate: 100%**

## Development Progress

### Phase 1: Data Extraction

- [x] Create project folders
- [x] Create virtual environment
- [x] Install required libraries
- [x] Create LeetCode integration script
- [x] Successfully fetch LeetCode profile
- [x] Format profile statistics
- [x] Fetch today's accepted submissions
- [x] Track multiple friends
- [x] Create terminal leaderboard

### Phase 2: Backend Development

- [x] Improve error handling
- [x] Organize backend code
- [x] Implement automated testing
- [x] Set up FastAPI
- [x] Create initial REST API endpoints
- [ ] Integrate real LeetCode data with REST API
- [ ] Set up MySQL database
- [ ] Integrate backend with database

### Phase 3: Frontend Development

- [ ] Set up React.js
- [ ] Configure Tailwind CSS
- [ ] Create dashboard
- [ ] Design user statistics cards
- [ ] Create leaderboard interface
- [ ] Connect frontend with backend
- [ ] Implement responsive design

### Phase 4: Advanced Features

- [ ] Historical progress tracking
- [ ] Weekly and monthly rankings
- [ ] Coding streak tracking
- [ ] Performance visualization
- [ ] User authentication
- [ ] Private friend groups
- [ ] Deployment

## Current Limitations

- Uses an unofficial LeetCode GraphQL endpoint.
- Daily tracking checks the 20 most recent accepted submissions.
- Daily activity may be undercounted when submissions exceed the retrieval limit.
- Previously solved questions accepted again count towards daily activity.
- Historical statistics are not stored yet.
- REST API user and leaderboard endpoints currently return placeholder responses.
- Frontend and database integration are pending.
- API testing currently produces a non-blocking dependency deprecation warning.

## Project Status

Under active development.

- Day 1: Project setup and data extraction — Completed
- Day 2: Multiple users and leaderboard — Completed
- Day 3: Error handling and unit testing — Completed
- Day 4: FastAPI foundation and API testing — Completed
- Day 5: Real LeetCode API integration — Upcoming
