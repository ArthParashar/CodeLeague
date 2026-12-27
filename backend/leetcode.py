from datetime import datetime, timezone, timedelta
import requests
url = "https://leetcode.com/graphql"
username = input("Enter LeetCode username: ")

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

user = data["data"]["matchedUser"]

stats = user["submitStats"]["acSubmissionNum"]

print("\n========== CODELEAGUE ==========")
print("Username:", user["username"])
print("--------------------------------")

for item in stats:
    print(item["difficulty"], ":", item["count"])

print("================================")



ist = timezone(timedelta(hours=5, minutes=30))

today = datetime.now(ist).date()

submissions = data["data"]["recentAcSubmissionList"]

solved_today = set()

print("\nToday's Accepted Questions:")
print("--------------------------------")

for submission in submissions:

    timestamp = int(submission["timestamp"])

    date = datetime.fromtimestamp(timestamp, ist)

    if date.date() == today:

        if submission["titleSlug"] not in solved_today:

            solved_today.add(submission["titleSlug"])

            time = date.strftime("%I:%M:%S %p")

            print(submission["title"], "-", time)

print("--------------------------------")
print("Questions Solved Today:", len(solved_today))
