
from fastapi import FastAPI

app = FastAPI(
    title="CodeLeague API",
    description="A competitive LeetCode progress tracking API",
    version="0.1.0"
)


@app.get("/")
def home():

    return {
        "message": "Welcome to CodeLeague API",
        "version": "0.1.0"
    }


@app.get("/health")
def health():

    return {
        "status": "healthy",
        "service": "CodeLeague Backend"
    }

@app.get("/user/{username}")
def get_user(username: str):

    return {
        "username": username,
        "message": "User endpoint working"
    }

@app.get("/leaderboard")
def leaderboard(limit: int = 10, sort: str = "today"):

    return {
        "limit": limit,
        "sort": sort,
        "message": "Leaderboard endpoint working"
    }