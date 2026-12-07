# Weekly Study Time Tracker

A menu-driven Python application that helps a student track, analyze, and visualize weekly study sessions using Object-Oriented Programming (`StudySession`), CSV persistence (`study_log.csv`), `NumPy`, `Pandas`, `Matplotlib`, and `Seaborn`.

## Program Plan
- **Fields & Data Model:** Each session stores `day` (`1`–`7`, where `1` = Monday), `subject` (non-empty string), and `minutes` (positive integer), represented by a `StudySession` class and saved in `study_log.csv`.
- **Console Menu:** A `while True` loop in `main.py` routes options `1`–`5` (`Add a study session`, `View saved sessions`, `Show study time summary`, `Display charts`, `Exit`) to dedicated functions.
- **Analysis & Visualization:** Option `3` uses `NumPy` and `Pandas` to compute total time, average session length, longest session, and grouped totals by subject and day; Option `4` generates and saves charts in `charts/`.

## Setup & Run Instructions
1. Clone the repository:
   ```bash
   git clone [https://github.com/lakshika67/Weekly_Study_Tracker.git](https://github.com/lakshika67/Weekly_Study_Tracker.git)
   cd Weekly_Study_Tracker
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the application:
   ```bash
   python main.py
   ```
4. Use menu options `1`–`5` to add sessions, view saved sessions, view the summary, generate charts, or exit.

## Test Results
1. **Valid Entry Test:** Selected option `1` and entered day `2`, subject `Python`, and minutes `40`. The program validated the input, appended `2,Python,40` to `study_log.csv`, and displayed the saved session when viewing records or restarting `main.py`.
2. **Invalid Minutes Entry Test:** Selected option `1` and entered negative/non-positive or non-numeric minutes (such as `-15`, `0`, or `abc`). The `try/except` validation blocked the entry and printed a clear error message without crashing the menu loop.
3. **Missing CSV File Test:** Temporarily renamed/removed `study_log.csv` and selected options `2`, `3`, and `4`. The program caught the missing file cleanly and printed a clear message (`study_log.csv not found`) instead of throwing an unhandled error.

## Chart Observations
1. **Subject Distribution (`minutes_by_subject.png`):** Across the initial dataset, **Python** accounts for the highest total study time (**310 minutes** across 4 sessions), ahead of **Math** (**135 minutes**) and **Databases** (**130 minutes**).
2. **Daily Trend (`minutes_by_day.png`):** Study time is active across all seven days with peaks on **Monday (105 minutes)** and **Friday (100 minutes)**, and a dip on **Sunday (35 minutes)** after a strong **Saturday (90 minutes)** session.
