import csv
from pathlib import Path

CSV_FILE = Path("study_log.csv")
DAY_NAMES = {
    1: "Monday",
    2: "Tuesday",
    3: "Wednesday",
    4: "Thursday",
    5: "Friday",
    6: "Saturday",
    7: "Sunday",
}


class StudySession:
    def __init__(self, day: int, subject: str, minutes: int) -> None:
        self.day = day
        self.subject = subject.strip()
        self.minutes = minutes

    def to_row(self) -> list:
        return [self.day, self.subject, self.minutes]

    def __str__(self) -> str:
        day_label = DAY_NAMES.get(self.day, f"Day {self.day}")
        return f"{day_label} ({self.day}) | {self.subject} | {self.minutes} mins"


def ensure_csv_exists() -> None:
    if not CSV_FILE.exists():
        with CSV_FILE.open("w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(["day", "subject", "minutes"])


def add_session() -> None:
    print("\n--- Add a Study Session ---")
    try:
        day = int(input("Enter day (1-7, 1=Monday): ").strip())
        if day < 1 or day > 7:
            print("Error: Day must be between 1 and 7.")
            return

        subject = input("Enter subject: ").strip()
        if not subject:
            print("Error: Subject cannot be empty.")
            return

        minutes = int(input("Enter minutes studied (positive whole number): ").strip())
        if minutes <= 0:
            print("Error: Minutes must be a positive whole number greater than 0.")
            return

        session = StudySession(day, subject, minutes)
        ensure_csv_exists()

        with CSV_FILE.open("a", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(session.to_row())

        print(f"Saved: {session}")
    except ValueError:
        print("Error: Please enter valid whole numbers for day and minutes.")


def view_sessions() -> None:
    print("\n--- Saved Study Sessions ---")
    try:
        if not CSV_FILE.exists():
            print("Error: study_log.csv not found. Add a session first.")
            return

        with CSV_FILE.open("r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            rows = list(reader)

        if not rows:
            print("No study sessions recorded yet.")
            return

        for idx, row in enumerate(rows, start=1):
            session = StudySession(
                day=int(row["day"]),
                subject=row["subject"],
                minutes=int(row["minutes"]),
            )
            print(f"{idx}. {session}")
    except (ValueError, KeyError):
        print("Error: study_log.csv has invalid or corrupted formatting.")


def show_summary() -> None:
    print("\n[Coming in Phase 3: NumPy & Pandas Summary]")


def display_charts() -> None:
    print("\n[Coming in Phase 4: Matplotlib & Seaborn Charts]")


def print_menu() -> None:
    print("\n=== Weekly Study Time Tracker ===")
    print("1. Add a study session")
    print("2. View saved sessions")
    print("3. Show study time summary")
    print("4. Display charts")
    print("5. Exit")


def main() -> None:
    while True:
        print_menu()
        choice = input("Choose an option (1-5): ").strip()

        if choice == "1":
            add_session()
        elif choice == "2":
            view_sessions()
        elif choice == "3":
            show_summary()
        elif choice == "4":
            display_charts()
        elif choice == "5":
            print("Exiting Weekly Study Time Tracker. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 5.")


if __name__ == "__main__":
    main()
