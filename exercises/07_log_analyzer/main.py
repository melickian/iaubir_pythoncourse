
from pathlib import Path
from collections import Counter, defaultdict
from datetime import datetime


class InvalidLogTypeError(ValueError):
    """Raised when a log contains an unsupported type."""
    pass


def read_logs(file_path):
    """Read and validate log entries from a file."""

    logs = []
    valid_types = {"ERROR", "INFO", "WARNING"}

    with open(file_path, "r", encoding="utf-8") as file:
        for line_number, line in enumerate(file, start=1):

            line = line.strip()

            if not line:
                continue

            parts = line.split("/", 3)

            if len(parts) != 4:
                raise ValueError(
                    f"Invalid log format at line {line_number}"
                )

            date, time, log_type, message = parts
            log_type = log_type.upper()

            if log_type not in valid_types:
                print(
                    f"Warning: Invalid log type '{log_type}' "
                    f"at line {line_number}"
                )
                raise InvalidLogTypeError(
                    f"Unsupported log type: {log_type}"
                )

            datetime.strptime(
                f"{date} {time}",
                "%Y-%m-%d %H:%M:%S"
            )

            logs.append({
                "date": date,
                "time": time,
                "type": log_type,
                "message": message
            })

    return logs


def save_errors(logs, file_path):
    """Save all ERROR logs in a separate file."""

    error_logs = [
        log for log in logs if log["type"] == "ERROR"
    ]

    with open(file_path, "w", encoding="utf-8") as file:
        for log in error_logs:
            file.write(
                f'{log["date"]}/{log["time"]}/'
                f'{log["type"]}/{log["message"]}\n'
            )

    print(f"{len(error_logs)} error logs saved to {file_path}")


def count_logs_by_date(logs, target_date):
    """Count log types on a specific date."""

    daily_logs = [
        log for log in logs if log["date"] == target_date
    ]

    counts = Counter(log["type"] for log in daily_logs)

    print(f"\nLog statistics for {target_date}:")

    for log_type in ["ERROR", "INFO", "WARNING"]:
        print(f"{log_type}: {counts[log_type]}")


def find_day_with_most_errors(logs):
    """Find the day with the highest number of errors."""

    error_counts = defaultdict(int)

    for log in logs:
        if log["type"] == "ERROR":
            error_counts[log["date"]] += 1

    if not error_counts:
        print("\nNo error logs found.")
        return

    max_errors = max(error_counts.values())

    print("\nDay(s) with the most errors:")

    for date, count in sorted(error_counts.items()):
        if count == max_errors:
            print(f"{date}: {count} errors")


def main():
    file_path = input("Enter log file path: ").strip()

    try:
        logs = read_logs(file_path)

        error_file = Path(file_path).parent / "Error.log"
        save_errors(logs, error_file)

        target_date = input(
            "\nEnter date (YYYY-MM-DD): "
        ).strip()

        datetime.strptime(target_date, "%Y-%m-%d")

        count_logs_by_date(logs, target_date)
        find_day_with_most_errors(logs)

    except FileNotFoundError:
        print("Error: Log file not found.")

    except InvalidLogTypeError as error:
        print(f"Exception: {error}")

    except ValueError as error:
        print(f"Invalid input: {error}")


if __name__ == "__main__":
    main()
