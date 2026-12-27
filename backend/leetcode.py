
import requests
from datetime import datetime, timezone, timedelta

url = "https://leetcode.com/graphql"

query = """
query userStats($username: String!) {
    matchedUser(username: $username) {
        username
        submitStats {
            acSubmissionNum {
                difficulty
                count
            }
        }
    }

    recentAcSubmissionList(username: $username, limit: 20) {
        id
        title
        titleSlug
        timestamp
    }
}
"""


def get_user_stats(username):

    response = requests.post(
        url,
        json={
            "query": query,
            "variables": {"username": username}
        },
        timeout=15
    )

    response.raise_for_status()

    data = response.json()

    if data.get("errors"):
        raise ValueError("GraphQL request failed")

    user = data["data"]["matchedUser"]

    if user is None:
        return None

    stats = user["submitStats"]["acSubmissionNum"]

    result = {
        "username": user["username"],
        "total": 0,
        "easy": 0,
        "medium": 0,
        "hard": 0,
        "today": 0
    }

    for item in stats:

        difficulty = item["difficulty"]
        count = item["count"]

        if difficulty == "All":
            result["total"] = count

        elif difficulty == "Easy":
            result["easy"] = count

        elif difficulty == "Medium":
            result["medium"] = count

        elif difficulty == "Hard":
            result["hard"] = count

    ist = timezone(timedelta(hours=5, minutes=30))
    today = datetime.now(ist).date()

    submissions = data["data"]["recentAcSubmissionList"]

    solved_today = set()
    questions = []

    for submission in submissions:

        timestamp = int(submission["timestamp"])
        date = datetime.fromtimestamp(timestamp, ist)

        if date.date() == today:

            if submission["titleSlug"] not in solved_today:

                solved_today.add(submission["titleSlug"])

                questions.append({
                    "title": submission["title"],
                    "time": date.strftime("%I:%M:%S %p")
                })

    result["today"] = len(solved_today)
    result["questions"] = questions

    return result


if __name__ == "__main__":

    username = input("Enter LeetCode username: ")

    result = get_user_stats(username)

    if result is None:
        print("User not found")
    else:
        print(result)
