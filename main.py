import csv
from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns

CSV_FILE = Path("study_log.csv")
CHARTS_DIR = Path("charts")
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


def load_dataframe() -> pd.DataFrame | None:
    if not CSV_FILE.exists():
        print("Error: study_log.csv not found. Add a study session first.")
        return None
    try:
        df = pd.read_csv(CSV_FILE)
        if df.empty:
            print("Error: study_log.csv is empty. Add a study session first.")
            return None
        df["day"] = pd.to_numeric(df["day"], errors="raise").astype(int)
        df["minutes"] = pd.to_numeric(df["minutes"], errors="raise").astype(int)
        df["subject"] = df["subject"].astype(str).str.strip()
        return df
    except (pd.errors.EmptyDataError, ValueError, KeyError):
        print("Error: study_log.csv has missing columns or invalid data.")
        return None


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
    df = load_dataframe()
    if df is None:
        return

    for idx, row in df.iterrows():
        session = StudySession(
            day=int(row["day"]),
            subject=str(row["subject"]),
            minutes=int(row["minutes"]),
        )
        print(f"{idx + 1}. {session}")


def show_summary() -> None:
    print("\n--- Study Time Summary ---")
    df = load_dataframe()
    if df is None:
        return

    minutes_arr = df["minutes"].to_numpy()
    total_minutes = int(np.sum(minutes_arr))
    avg_minutes = float(np.mean(minutes_arr))
    longest_session = int(np.max(minutes_arr))

    print(f"Total study time: {total_minutes} minutes")
    print(f"Average minutes per session: {avg_minutes:.2f} minutes")
    print(f"Longest session: {longest_session} minutes")

    by_subject = df.groupby("subject")["minutes"].sum().sort_values(ascending=False)
    print("\nTotal Minutes by Subject:")
    for subject, mins in by_subject.items():
        print(f"  {subject}: {int(mins)} minutes")

    by_day = df.groupby("day")["minutes"].sum().sort_index()
    print("\nTotal Minutes by Day:")
    for day_num, mins in by_day.items():
        day_label = DAY_NAMES.get(int(day_num), f"Day {day_num}")
        print(f"  {day_label} (Day {int(day_num)}): {int(mins)} minutes")


def display_charts() -> None:
    print("\n--- Generating Charts ---")
    df = load_dataframe()
    if df is None:
        return

    try:
        CHARTS_DIR.mkdir(parents=True, exist_ok=True)

        # Chart 1: Bar chart of total minutes by subject (using Seaborn + Matplotlib)
        by_subject = (
            df.groupby("subject", as_index=False)["minutes"]
            .sum()
            .sort_values(by="minutes", ascending=False)
        )
        plt.figure(figsize=(8, 5))
        sns.barplot(data=by_subject, x="subject", y="minutes", palette="viridis")
        plt.title("Total Study Minutes by Subject")
        plt.xlabel("Subject")
        plt.ylabel("Total Minutes")
        plt.tight_layout()
        subject_chart_path = CHARTS_DIR / "minutes_by_subject.png"
        plt.savefig(subject_chart_path, dpi=150)
        plt.show()
        plt.close()

        # Chart 2: Line chart of total minutes by recorded day in day order
        by_day = (
            df.groupby("day", as_index=False)["minutes"]
            .sum()
            .sort_values(by="day", ascending=True)
        )
        by_day["day_label"] = by_day["day"].map(
            lambda d: f"{DAY_NAMES.get(int(d), f'Day {d}')} ({int(d)})"
        )
        plt.figure(figsize=(8, 5))
        plt.plot(
            by_day["day_label"],
            by_day["minutes"],
            marker="o",
            linestyle="-",
            linewidth=2,
            color="tab:blue",
        )
        plt.title("Total Study Minutes by Day")
        plt.xlabel("Day of Week")
        plt.ylabel("Total Minutes")
        plt.xticks(rotation=25)
        plt.grid(True, linestyle="--", alpha=0.5)
        plt.tight_layout()
        day_chart_path = CHARTS_DIR / "minutes_by_day.png"
        plt.savefig(day_chart_path, dpi=150)
        plt.show()
        plt.close()

        print(f"Charts saved in '{CHARTS_DIR}/': minutes_by_subject.png and minutes_by_day.png")
    except Exception as exc:
        print(f"Error while generating charts: {exc}")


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
