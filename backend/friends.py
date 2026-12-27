
from leetcode import get_user_stats


usernames = input("Enter LeetCode usernames separated by commas: ")

friends = [
    username.strip()
    for username in usernames.split(",")
    if username.strip()
]

friends = list(dict.fromkeys(friends))

all_stats = []

for username in friends:

    print("Fetching data for:", username)

    try:
        result = get_user_stats(username)

        if result is not None:
            all_stats.append(result)

        else:
            print("User not found:", username)

    except Exception as error:
        print("Error fetching", username, ":", error)


if not all_stats:
    print("\nNo user statistics available.")
    print("Please check your usernames or internet connection.")
    exit()

all_stats.sort(
    key=lambda user: (
        -user["today"],
        -user["total"],
        user["username"].lower()
    )
)

print("\n================ CODELEAGUE DAILY LEADERBOARD ================")

print(f"{'Rank':<6}{'Username':<22}{'Today':<8}{'Total':<8}{'Easy':<7}{'Medium':<9}{'Hard':<6}")

print("-" * 66)

for rank, user in enumerate(all_stats, start=1):

    print(
        f"{rank:<6}"
        f"{user['username']:<22}"
        f"{user['today']:<8}"
        f"{user['total']:<8}"
        f"{user['easy']:<7}"
        f"{user['medium']:<9}"
        f"{user['hard']:<6}"
    )

print("-" * 66)
