
from datetime import datetime
from collections import defaultdict


def collect_logins():
    logins = []

    print("Enter login records.")
    print("Format: YYYY-MM-DD HH:MM username")
    print("Example: 2026-12-07 08:15 ali")
    print("Press Enter to finish.\n")

    while True:
        record = input("Login record: ").strip()

        if record == "":
            break

        try:
            parts = record.rsplit(" ", 1)

            login_time = datetime.strptime(
                parts[0],
                "%Y-%m-%d %H:%M"
            )

            username = parts[1]

            logins.append((login_time, username))

        except (ValueError, IndexError):
            print("Invalid format. Try again.")

    return logins


def group_logins_by_day(logins):
    daily_logins = defaultdict(list)

    for login_time, username in logins:
        day = login_time.date()

        daily_logins[day].append((login_time, username))

    return daily_logins


def show_daily_login_counts(daily_logins):
    print("\n--- Login Count per User per Day ---")

    for day, records in sorted(daily_logins.items()):
        user_counts = defaultdict(int)

        for login_time, username in records:
            user_counts[username] += 1

        print(f"\nDate: {day}")

        for username, count in sorted(user_counts.items()):
            print(f"{username}: {count} login(s)")


def show_unique_users_per_day(daily_logins):
    print("\n--- Unique Users per Day ---")

    for day, records in sorted(daily_logins.items()):
        unique_users = sorted({
            username for login_time, username in records
        })

        print(f"\nDate: {day}")
        print(f"Number of unique users: {len(unique_users)}")
        print("Users:", ", ".join(unique_users))


def show_once_login_users(daily_logins):
    print("\n--- Users Who Logged in Once per Day ---")

    for day, records in sorted(daily_logins.items()):
        user_counts = defaultdict(int)

        for login_time, username in records:
            user_counts[username] += 1

        once_users = sorted([
            username for username, count in user_counts.items()
            if count == 1
        ])

        print(f"\nDate: {day}")

        if once_users:
            print("Users:", ", ".join(once_users))
        else:
            print("No users logged in exactly once.")


def show_login_intervals(daily_logins):
    print("\n--- Login Intervals for Users with More Than 3 Logins ---")

    for day, records in sorted(daily_logins.items()):
        user_logins = defaultdict(list)

        for login_time, username in records:
            user_logins[username].append(login_time)

        for username, times in sorted(user_logins.items()):
            times.sort()

            if len(times) > 3:
                print(f"\nDate: {day}")
                print(f"User: {username}")
                print(f"Total logins: {len(times)}")

                for i in range(1, len(times)):
                    interval = times[i] - times[i - 1]

                    total_minutes = int(interval.total_seconds() // 60)
                    hours = total_minutes // 60
                    minutes = total_minutes % 60

                    print(
                        f"{times[i - 1].strftime('%H:%M')} -> "
                        f"{times[i].strftime('%H:%M')}: "
                        f"{hours} hour(s), {minutes} minute(s)"
                    )


def main():
    logins = collect_logins()

    if not logins:
        print("No login records entered.")
        return

    daily_logins = group_logins_by_day(logins)

    show_daily_login_counts(daily_logins)
    show_unique_users_per_day(daily_logins)
    show_once_login_users(daily_logins)
    show_login_intervals(daily_logins)


if __name__ == "__main__":
    main()
