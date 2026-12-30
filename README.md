# CodeLeague

CodeLeague is a LeetCode progress tracking and competitive coding
leaderboard platform designed to help friends track, compare, and
improve their problem-solving performance.

The platform aims to make competitive programming more engaging
through daily progress tracking, leaderboards, historical statistics,
coding streaks, and performance visualization.

## Project Status

Currently under active development.

- Development milestone: Day 6 of 21
- Backend development: In progress
- LeetCode API integration: Completed
- Leaderboard API: Completed
- MySQL database integration: Completed
- Historical snapshot storage: Completed
- Automated testing: 33/33 tests passed
- Frontend development: Pending

---

## Planned Features

- Daily LeetCode progress tracking
- Friends leaderboard
- Weekly and monthly rankings
- Difficulty-wise problem statistics
- Coding streak tracking
- Historical performance tracking
- Performance visualization
- Private friend groups
- Automated statistics collection
- Snapshot-based daily progress calculation

---

## Technology Stack

### Backend

- Python
- FastAPI
- Uvicorn
- Requests
- LeetCode GraphQL API
- Python-dotenv

### Database

- MySQL
- MySQL Connector/Python

### Testing

- Pytest
- HTTPX
- FastAPI TestClient
- Python unittest.mock

### Frontend (Planned)

- React.js
- Tailwind CSS

### Development Tools

- Visual Studio Code
- Git
- GitHub
- MySQL Workbench

---

## Current Features

### 1. LeetCode Profile Statistics

Retrieve publicly available LeetCode profile statistics, including:

- Username
- Total problems solved
- Easy problems solved
- Medium problems solved
- Hard problems solved

### 2. Daily Accepted Submission Tracking

Retrieve recent accepted submissions and identify unique problems
submitted successfully during the current day.

- Indian Standard Time (IST) support
- Duplicate submission filtering
- Previous-day submission filtering
- Daily accepted problem count

### 3. Multiple User Tracking

Retrieve statistics for multiple LeetCode users dynamically.

- No hardcoded friend usernames
- Multiple profile statistics retrieval
- Duplicate username filtering in the leaderboard API

### 4. Leaderboard

Generate a leaderboard using LeetCode user statistics.

- Dynamic username input
- Configurable leaderboard size
- Duplicate username prevention
- Invalid input handling
- Partial failure handling

### 5. REST API

FastAPI endpoints provide access to LeetCode profile statistics
and leaderboard functionality.

### 6. Persistent Database Storage

MySQL integration provides persistent storage for tracked users
and historical LeetCode statistics.

- Automatic user registration during snapshot collection
- Unique username storage
- User and snapshot relationships
- Timestamped statistics
- Historical statistics retrieval
- Transaction rollback on database operation failures

### 7. Statistics Snapshot Collection

Collect and store a user's LeetCode statistics at a specific
point in time.

Each snapshot contains:

- User reference
- Total problems solved
- Easy problems solved
- Medium problems solved
- Hard problems solved
- Recording timestamp

Multiple snapshots can be stored for the same user without
creating duplicate user records.

This establishes the foundation for future daily, weekly,
and monthly progress tracking.

### 8. Secure Database Configuration

- Environment-based database credentials
- Dedicated database application user
- Restricted database permissions
- Private environment files excluded from Git
- Example environment configuration provided
- Parameterized SQL queries

---

## Project Architecture

```mermaid
flowchart TD
    A[LeetCode GraphQL API] --> B[Python Backend]
    B --> C[Profile Statistics]
    B --> D[Daily Submission Tracking]
    C --> E[FastAPI]
    D --> E
    E --> F[Leaderboard API]
    C --> G[Snapshot Collection]
    G --> H[(MySQL Database)]
    H --> I[Historical Statistics]
    I -. Planned .-> J[Progress Analytics]
    E -. Planned .-> K[React Frontend]
    J -. Planned .-> K
```

---

## Project Structure

```text
CodeLeague/
|
|-- backend/
|   |-- .env.example
|   |-- check_database.py
|   |-- collect_snapshot.py
|   |-- database.py
|   |-- friends.py
|   |-- leetcode.py
|   |-- main.py
|   |-- requirements.txt
|   |-- schema.sql
|   |-- test_api.py
|   |-- test_leetcode.py
|   |-- test_database.py
|   |-- test_collect_snapshot.py
|
|-- frontend/
|-- .gitignore
|-- README.md
```

Local environment files, virtual environments, and Python cache
directories are excluded from version control.

---

## Installation and Setup

### Prerequisites

- Python 3
- Git
- MySQL Server 8.0 or compatible version
- MySQL Workbench (optional)

### 1. Clone the Repository

```bash
git clone https://github.com/ArthParashar/CodeLeague.git
cd CodeLeague
```

### 2. Navigate to the Backend

```bash
cd backend
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

If PowerShell blocks script execution:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\venv\Scripts\Activate.ps1
```

Linux/macOS:

```bash
source venv/bin/activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Database Setup

### 1. Create the Database

Open MySQL Workbench or the MySQL command-line client using
an administrative account.

Execute:

```sql
CREATE DATABASE IF NOT EXISTS codeleague;

USE codeleague;
```

### 2. Create the Database Tables

Execute the SQL statements provided in:

```text
backend/schema.sql
```

This creates the tables required for user management and
historical statistics storage.

### 3. Create a Dedicated Application User

```sql
CREATE USER 'codeleague_user'@'localhost'
IDENTIFIED BY 'REPLACE_WITH_A_STRONG_PASSWORD';

GRANT SELECT, INSERT, UPDATE
ON codeleague.*
TO 'codeleague_user'@'localhost';
```

Replace the example password with a strong local password.

The application should not use the MySQL root account for
normal database operations.

### 4. Configure Environment Variables

Create a local `.env` file inside the backend directory
using `.env.example` as a template.

Windows PowerShell:

```powershell
Copy-Item .env.example .env
```

Linux/macOS:

```bash
cp .env.example .env
```

Configure the following variables:

```env
DB_HOST=localhost
DB_PORT=3306
DB_USER=codeleague_user
DB_PASSWORD=your_database_password
DB_NAME=codeleague
```

Replace the placeholder password with your actual local
database password.

Never commit the `.env` file to GitHub.

### 5. Verify Database Connectivity

```bash
python check_database.py
```

The script verifies:

- MySQL connectivity
- Selected database
- Connected database user
- Availability of database tables

---

## Database Schema

### Users Table

Stores registered LeetCode usernames.

| Column | Description |
|--------|-------------|
| user_id | Primary key |
| username | Unique LeetCode username |
| created_at | User creation timestamp |

### Statistics Snapshots Table

Stores historical LeetCode statistics.

| Column | Description |
|--------|-------------|
| snapshot_id | Primary key |
| user_id | Foreign key referencing users |
| total_solved | Total problems solved |
| easy_solved | Easy problems solved |
| medium_solved | Medium problems solved |
| hard_solved | Hard problems solved |
| recorded_at | Snapshot recording timestamp |

### Entity Relationship

```mermaid
erDiagram
    USERS ||--o{ STATISTICS_SNAPSHOTS : has

    USERS {
        int user_id PK
        varchar username UK
        timestamp created_at
    }

    STATISTICS_SNAPSHOTS {
        int snapshot_id PK
        int user_id FK
        int total_solved
        int easy_solved
        int medium_solved
        int hard_solved
        timestamp recorded_at
    }
```

A single user can have multiple historical statistics snapshots.

---

## Running the Application

### Retrieve LeetCode Statistics

```bash
python leetcode.py
```

### Run the Friends Leaderboard

```bash
python friends.py
```

### Collect a Statistics Snapshot

```bash
python collect_snapshot.py
```

Enter a valid LeetCode username when prompted.

The script:

1. Retrieves the user's current LeetCode statistics.
2. Registers the user if they do not already exist.
3. Stores the statistics in MySQL.
4. Returns the generated snapshot ID.
5. Displays the user's historical statistics.

Snapshot collection currently runs manually.

### Start the FastAPI Server

```bash
uvicorn main:app --reload
```

The backend server will be available at:

```text
http://127.0.0.1:8000
```

Interactive API documentation:

```text
http://127.0.0.1:8000/docs
```

Alternative API documentation:

```text
http://127.0.0.1:8000/redoc
```

---

## API Endpoints

### Get User Statistics

```http
GET /user/{username}
```

Example:

```text
http://127.0.0.1:8000/user/example_user
```

Replace `example_user` with a valid LeetCode username.

Returns publicly available profile statistics and recent
daily accepted submission information.

### Get Leaderboard

```http
GET /leaderboard
```

Query parameters:

| Parameter | Description |
|-----------|-------------|
| usernames | Comma-separated LeetCode usernames |
| limit | Maximum number of leaderboard entries |

Example:

```text
http://127.0.0.1:8000/leaderboard?usernames=user1,user2&limit=10
```

Replace the example usernames with valid LeetCode usernames.

Leaderboard validation:

- Usernames must not be empty.
- Duplicate usernames are filtered.
- Username duplication checks are case-insensitive.
- Default leaderboard limit is 10.
- Minimum leaderboard limit is 1.
- Maximum leaderboard limit is 50.
- Partial user retrieval failures are handled.

### API Error Handling

| Status Code | Description |
|-------------|-------------|
| 200 | Successful request |
| 400 | Invalid or empty input |
| 404 | LeetCode user not found |
| 422 | Invalid query parameter |
| 503 | External service connection failure |
| 504 | External service request timeout |

---

## Automated Testing

CodeLeague uses automated tests to verify backend functionality,
API validation, database operations, and snapshot collection.

### Run All Tests

```bash
python -m pytest -v
```

### Run Individual Test Suites

LeetCode unit tests:

```bash
python -m pytest test_leetcode.py -v
```

FastAPI tests:

```bash
python -m pytest test_api.py -v
```

Database tests:

```bash
python -m pytest test_database.py -v
```

Snapshot collection tests:

```bash
python -m pytest test_collect_snapshot.py -v
```

### Current Test Results

| Test Suite | Tests | Passed |
|------------|------:|-------:|
| LeetCode unit tests | 7 | 7 |
| FastAPI tests | 13 | 13 |
| Database unit tests | 7 | 7 |
| Snapshot collection tests | 6 | 6 |
| Total | 33 | 33 |

Current test pass rate: **100%**

### Database Test Coverage

- Database connection
- User creation and retrieval
- Snapshot insertion
- Historical statistics retrieval
- Empty historical records
- User creation failure
- Snapshot insertion failure
- Transaction rollback
- Database resource cleanup

### Snapshot Collection Test Coverage

- Successful snapshot collection
- Correct statistics mapping
- Invalid username handling
- Network failure handling
- Database insertion failure
- Zero solved problems

### Regression Testing

The complete automated test suite has been executed
successfully after integrating MySQL.

Results:

- 33 tests passed
- Zero test failures
- Existing backend functionality verified by the test suite
- Database record counts remained unchanged

### Offline Testing

The complete automated test suite was successfully executed
with:

- Internet connectivity disabled
- MySQL Server stopped

All 33 automated tests passed.

External API requests and database operations are mocked
where required, allowing automated tests to run without
live external services.

Actual profile retrieval and snapshot collection still
require the corresponding external services.

Mocked tests do not replace real database integration
testing. Live database connectivity and manual snapshot
storage have also been verified separately.

---

## Future Snapshot-Based Progress Tracking

The current daily accepted submission tracking mechanism
depends on publicly available recent LeetCode submissions.

To improve tracking reliability, CodeLeague plans to
calculate daily progress using historical statistics snapshots.

Example:

| Recording Time | Total Problems Solved |
|----------------|----------------------:|
| Monday 12:00 AM | 415 |
| Tuesday 12:00 AM | 423 |

```text
Daily Progress = Latest Total - Previous Total

Daily Progress = 423 - 415

Daily Progress = 8
```

This approach can help track users whose recent submissions
are unavailable, provided their aggregate profile statistics
remain publicly accessible.

The calculation measures the net increase in unique solved
problems rather than the total number of accepted submissions.

Planned improvements:

- Automatic daily snapshot collection
- IST-based day boundaries
- Daily progress calculation
- Weekly and monthly progress calculation
- Missing snapshot handling
- Duplicate scheduled snapshot prevention
- Historical leaderboard generation

The first stored snapshot establishes a baseline.

Missing snapshots will not be treated as zero progress.

---

## Development Roadmap

### Phase 1: Backend Foundation

- [x] Project initialization
- [x] Python environment setup
- [x] LeetCode API integration
- [x] Profile statistics retrieval
- [x] Daily accepted submission tracking
- [x] Duplicate submission filtering
- [x] Multiple user tracking
- [x] Terminal leaderboard
- [x] FastAPI setup
- [x] Profile statistics endpoint
- [x] Leaderboard endpoint
- [x] API validation and error handling
- [x] Automated backend testing

### Phase 2: Database and Historical Tracking

- [x] MySQL Server setup
- [x] Database schema design
- [x] Users table
- [x] Statistics snapshots table
- [x] Dedicated database application user
- [x] Environment variable configuration
- [x] Python database connectivity
- [x] Automatic user registration during collection
- [x] Manual statistics snapshot collection
- [x] Historical statistics retrieval
- [x] Database unit testing
- [x] Snapshot collection testing
- [x] Complete regression testing
- [x] Offline testing
- [x] Git security verification
- [ ] Automated snapshot scheduling
- [ ] Snapshot-based daily progress calculation
- [ ] Historical statistics API endpoints
- [ ] Weekly and monthly rankings

### Phase 3: Frontend Development

- [ ] React application setup
- [ ] Tailwind CSS integration
- [ ] User dashboard
- [ ] Leaderboard interface
- [ ] Backend API integration
- [ ] Historical performance charts
- [ ] Responsive design

### Phase 4: Advanced Features

- [ ] User authentication
- [ ] Private friend groups
- [ ] Coding streak tracking
- [ ] Advanced performance analytics
- [ ] Deployment
- [ ] Final documentation

---

## Development Progress

| Day | Development Milestone | Status |
|-----|-----------------------|--------|
| Day 1 | Project setup and backend foundation | Completed |
| Day 2 | LeetCode statistics and daily tracking | Completed |
| Day 3 | Multiple user tracking and leaderboard | Completed |
| Day 4 | Backend testing and FastAPI foundation | Completed |
| Day 5 | Functional REST API and API validation | Completed |
| Day 6 | MySQL integration and historical snapshot storage | Implementation completed |
| Day 7 | Further backend and progress tracking development | Pending |
| Days 8-14 | Frontend development | Planned |
| Days 15-21 | Advanced features and deployment | Planned |

Day 6 implementation and testing are complete.

---

## Current Limitations

- CodeLeague uses LeetCode's unofficial GraphQL interface.
- Changes to the external API may affect data retrieval.
- Daily accepted submission tracking depends on publicly
  available recent submissions.
- Recent accepted submission retrieval is limited to the
  latest 20 accepted submissions.
- Previously solved problems submitted again may appear
  in daily accepted submission statistics.
- Private or restricted profile information may be unavailable.
- Historical statistics are collected manually at present.
- Historical tracking begins only after the first snapshot.
- Snapshot-based daily progress calculation is not yet implemented.
- Automated snapshot scheduling is not yet implemented.
- Database-backed historical API endpoints are pending.
- Frontend development is pending.
- User authentication and private friend groups are pending.
- A non-blocking dependency deprecation warning may appear
  during automated API testing.

---

## Security and Privacy

CodeLeague is designed to retrieve publicly available
LeetCode statistics.

Security practices currently implemented:

- Database credentials stored in local environment variables.
- Dedicated MySQL application account.
- Restricted database privileges.
- Parameterized SQL queries.
- Private environment files excluded from version control.
- Dynamic leaderboard username input.
- No hardcoded friends' usernames.
- Mocked user data in automated tests.

Local database records and private credentials are not
included in the GitHub repository.

---

## Disclaimer

CodeLeague is an independent educational project and is
not officially affiliated with LeetCode.

The project uses publicly accessible LeetCode statistics
through an unofficial GraphQL interface.

External API availability and behaviour may change.

---

## Author

**Arth Parashar**

GitHub: https://github.com/ArthParashar

---

## Project Vision

CodeLeague aims to create a competitive and collaborative
coding environment where friends can track their progress,
stay consistent, compare performance, and motivate each
other to improve their problem-solving skills.