from leetcode import get_user_stats
from database import save_snapshot, get_user_history


def collect_snapshot(username):
    stats = get_user_stats(username)

    snapshot_id = save_snapshot(
        username=stats["username"],
        total_solved=stats["total"],
        easy_solved=stats["easy"],
        medium_solved=stats["medium"],
        hard_solved=stats["hard"]
    )

    return snapshot_id


if __name__ == "__main__":
    username = input("Enter LeetCode username: ").strip()

    if not username:
        print("Username cannot be empty.")

    else:
        try:
            snapshot_id = collect_snapshot(username)

            print("\nSnapshot saved successfully!")
            print("Snapshot ID:", snapshot_id)

            history = get_user_history(username)

            print("\nHistorical Statistics:")

            for record in history:
                print(record)

        except Exception as e:
            print("Error:", e)