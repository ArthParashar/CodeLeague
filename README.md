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
- Snapshot-based progress tracking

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
- Python unittest.mock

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
- FastAPI REST API backend
- Real-time LeetCode user statistics retrieval
- REST API-based friends leaderboard
- Dynamic path parameters
- Query parameters with default values
- Automatic input type validation
- Leaderboard limit validation
- Duplicate username prevention
- Empty username validation
- HTTP status code-based error handling
- Partial leaderboard failure handling
- Interactive API documentation using Swagger UI
- Automated unit and API testing
- Mocked external API requests
- Python dependency management

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | / | API welcome message |
| GET | /health | Backend health check |
| GET | /user/{username} | Retrieve real LeetCode user statistics |
| GET | /leaderboard | Retrieve ranked friends leaderboard |

### Leaderboard Query Parameters

- `usernames`: Comma-separated LeetCode usernames
- `limit`: Maximum number of leaderboard entries (1-50)

### Example API Requests

Retrieve user statistics:

```http
GET /user/user1
```

Retrieve friends leaderboard:

```http
GET /leaderboard?usernames=usernames=user1,user2&limit=10
```

### Error Handling

| Status Code | Description |
|-------------|-------------|
| 200 | Successful request |
| 400 | Invalid or empty username input |
| 404 | LeetCode user not found |
| 422 | Invalid query parameters |
| 503 | LeetCode service unavailable |
| 504 | LeetCode request timeout |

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

If PowerShell blocks script execution, run:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

Then activate the virtual environment again.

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

CodeLeague uses pytest and FastAPI TestClient to verify
backend functionality and prevent regressions during
development.

External LeetCode API requests are mocked using Python's
unittest.mock library to ensure predictable testing
without depending on live API availability.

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
- Dynamic user statistics endpoint
- Default leaderboard parameters
- Custom leaderboard parameters
- Invalid leaderboard limit handling
- Nonexistent endpoint handling
- Duplicate username handling
- Empty username handling
- Invalid LeetCode user handling
- Network connection failure handling
- Request timeout handling
- Partial leaderboard failure handling

### Running Tests

From the backend directory:

```bash
python -m pytest -v
```

### Current Test Status

| Test Category | Total | Passed |
|---------------|-------|--------|
| Unit Tests | 7 | 7 |
| API Tests | 13 | 13 |
| Total | 20 | 20 |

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
- [x] Implement automated unit testing
- [x] Set up FastAPI
- [x] Create REST API endpoints
- [x] Integrate real LeetCode data with REST API
- [x] Implement query parameter validation
- [x] Implement duplicate username handling
- [x] Implement empty username validation
- [x] Implement HTTP status code-based error handling
- [x] Implement partial leaderboard failure handling
- [x] Implement mocked API testing
- [ ] Set up MySQL database
- [ ] Design database schema
- [ ] Integrate backend with database
- [ ] Implement historical statistics storage
- [ ] Implement snapshot-based daily progress tracking
- [ ] Implement automated snapshot collection
- [ ] Implement database integration testing

### Phase 3: Frontend Development

- [ ] Set up React.js
- [ ] Configure Tailwind CSS
- [ ] Create dashboard
- [ ] Design user statistics cards
- [ ] Create leaderboard interface
- [ ] Connect frontend with backend
- [ ] Implement responsive design

### Phase 4: Advanced Features

- [ ] Historical progress visualization
- [ ] Weekly and monthly rankings
- [ ] Coding streak tracking
- [ ] Performance visualization
- [ ] User authentication
- [ ] Private friend groups
- [ ] Deployment

## Planned Snapshot-Based Progress Tracking

CodeLeague currently tracks daily activity using recent
accepted submissions retrieved from LeetCode.

However, some users may hide their recent submission
history, making submission-based tracking incomplete.

To address this limitation, CodeLeague plans to implement
a snapshot-based progress tracking system.

The system will:

1. Retrieve a user's total solved question count.
2. Store the count and timestamp in the database.
3. Retrieve the updated count at regular intervals.
4. Calculate the difference between recorded snapshots.
5. Use the difference to estimate newly solved questions.

### Example

| Snapshot | Total Solved |
|----------|--------------|
| Day 1 - 12:00 AM | 415 |
| Day 2 - 12:00 AM | 420 |

Newly solved questions during the recorded interval:

420 - 415 = 5 questions

This approach will allow CodeLeague to track newly solved
questions even when recent submission histories are hidden,
provided that total solved statistics remain accessible.

Snapshot-based tracking will also provide a foundation for
historical statistics, weekly rankings and monthly rankings.

Unlike submission-based tracking, this method measures the
net increase in total solved questions and does not count
previously solved questions accepted again.

## Current Limitations

- Uses an unofficial LeetCode GraphQL endpoint.
- Daily tracking checks the 20 most recent accepted submissions.
- Daily activity may be undercounted when submissions exceed the retrieval limit.
- Previously solved questions accepted again count towards submission-based daily activity.
- Daily activity tracking may be incomplete for users with hidden submission histories.
- Historical statistics are not stored yet.
- Snapshot-based daily progress tracking is not implemented yet.
- Snapshot-based tracking will require accessible total solved statistics.
- MySQL database integration is pending.
- No graphical frontend is available yet.
- User authentication and private friend groups are not implemented yet.
- API testing currently produces a non-blocking dependency deprecation warning.

## Project Status

Under active development.

| Development Day | Objective | Status |
|-----------------|-----------|--------|
| Day 1 | Project setup and data extraction | Completed |
| Day 2 | Multiple users and leaderboard | Completed |
| Day 3 | Error handling and unit testing | Completed |
| Day 4 | FastAPI foundation and API testing | Completed |
| Day 5 | Real LeetCode API integration and mocked API testing | Completed |
| Day 6 | MySQL database setup and integration | Upcoming |