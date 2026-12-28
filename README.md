
# CodeLeague

A competitive LeetCode progress tracking platform
that allows friends to track, compare and improve
their problem-solving performance.

## Planned Features

- Daily problem-solving tracker
- Friends leaderboard
- Weekly and monthly rankings
- Difficulty-wise statistics
- Coding streaks
- Performance visualization
- Private friend groups

## Technology Stack

- Frontend: React.js, Tailwind CSS (Planned)
### Backend
- Python
- FastAPI
- Uvicorn
- LeetCode GraphQL API
- Requests

### Testing
- Pytest
- HTTPX
- FastAPI TestClient

### Version Control
- Git
- GitHub


- Database: MySQL (Planned)
- Data Source: LeetCode GraphQL


## Automated Testing

CodeLeague uses pytest to verify backend functionality
and prevent regressions during development.

### Test Coverage

- Profile statistics extraction
- Daily accepted submission tracking
- Duplicate submission prevention
- Previous-day submission filtering
- Network connection failure handling
- Request timeout handling
- Invalid username handling

### Running Tests

From the backend directory:

```bash
python -m pytest -v
```

Current test status: 7 out of 7 tests passing.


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
- [ ] Set up FastAPI
- [ ] Create REST API endpoints
- [ ] Set up MySQL database
- [ ] Integrate backend with database


## Current Features

- Retrieve LeetCode profile statistics
- Track daily accepted questions in IST
- Prevent duplicate question counting
- Track multiple LeetCode users
- Accept usernames dynamically
- Generate a ranked terminal leaderboard
- Handle failed user requests
- Structured and reusable backend functions
- HTTP and GraphQL error handling
- Network failure and timeout handling
- Automated unit testing using pytest
- Python dependency management

## Current Limitations

- Uses an unofficial LeetCode GraphQL endpoint.
- Daily tracking checks the 20 most recent accepted submissions.
- Previously solved questions accepted again count towards daily activity.
- Historical statistics are not stored yet.
- Currently operates through the terminal.

## Project Status

Under active development.
