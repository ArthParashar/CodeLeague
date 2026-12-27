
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

submissions = data["data"]["recentAcSubmissionList"]

print("\nRecent Accepted Submissions:")

for submission in submissions:
    print(submission["title"], submission["timestamp"])