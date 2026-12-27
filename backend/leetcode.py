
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

def fetch_leetcode_data(username):

    try:

        response = requests.post(
            url,
            json={
                "query": query,
                "variables": {"username": username}
            },
            timeout=15
        )

        response.raise_for_status()

    except requests.exceptions.Timeout:
        raise ValueError("LeetCode request timed out")

    except requests.exceptions.ConnectionError:
        raise ValueError("Unable to connect to LeetCode")

    except requests.exceptions.HTTPError as error:

        status = error.response.status_code

        if status == 429:
            raise ValueError("Too many requests. Try again later")

        raise ValueError(f"LeetCode HTTP error: {status}")

    except requests.exceptions.RequestException as error:
        raise ValueError(f"Request failed: {error}")

    try:
        data = response.json()

    except ValueError:
        raise ValueError("Invalid JSON response from LeetCode")

    if data.get("errors"):
        message = data["errors"][0].get(
            "message", "Unknown GraphQL error"
        )
        raise ValueError(f"GraphQL error: {message}")

    if not isinstance(data.get("data"), dict):
        raise ValueError("Unexpected API response")

    return data


def process_user_stats(data):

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

def get_user_stats(username):

    data = fetch_leetcode_data(username)

    result = process_user_stats(data)

    return result


if __name__ == "__main__":

    username = input("Enter LeetCode username: ").strip()

    if not username:
        print("Username cannot be empty")

    else:
        try:
            result = get_user_stats(username)

            if result is None:
                print("User not found")
            else:
                print(result)

        except ValueError as error:
            print("Error:", error)
