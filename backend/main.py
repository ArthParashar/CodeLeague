from leetcode import get_user_stats
from fastapi import FastAPI, HTTPException, Query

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

    try:
        data = get_user_stats(username)
        return data

    except Exception as e:

        error = str(e).lower()

        if "does not exist" in error or "not found" in error:
            raise HTTPException(
                status_code=404,
                detail="LeetCode user not found"
            )

        elif "timeout" in error or "timed out" in error:
            raise HTTPException(
                status_code=504,
                detail="LeetCode request timed out"
            )

        elif "unable to connect" in error:
            raise HTTPException(
                status_code=503,
                detail="Unable to connect to LeetCode"
            )

        else:
            raise HTTPException(
                status_code=500,
                detail="An unexpected error occurred"
            )

@app.get("/leaderboard")
def get_leaderboard(
    usernames: str = Query(..., description="Comma-separated LeetCode usernames"),
    limit: int = Query(default=10, ge=1, le=50)
):

    friends = []
    seen = set()

    for username in usernames.split(","):

        username = username.strip()

        if username and username.lower() not in seen:
            friends.append(username)
            seen.add(username.lower())

    if not friends:
        raise HTTPException(
            status_code=400,
            detail="At least one username is required"
        )

    if len(friends) > 50:
        raise HTTPException(
            status_code=400,
            detail="Maximum 50 usernames allowed"
        )

    leaderboard = []
    errors = []

    for username in friends:

        try:
            data = get_user_stats(username)
            leaderboard.append(data)

        except Exception as e:
            errors.append({
                "username": username,
                "error": str(e)
            })

    leaderboard.sort(
        key=lambda user: (user["today"], user["total"]),
        reverse=True
    )

    leaderboard = leaderboard[:limit]

    for rank, user in enumerate(leaderboard, start=1):
        user["rank"] = rank

    return {
        "total_users": len(leaderboard),
        "leaderboard": leaderboard,
        "errors": errors
    }