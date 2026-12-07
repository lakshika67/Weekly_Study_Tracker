# Weekly Study Time Tracker

## 1. Project Overview

The Weekly Study Time Tracker is a Python-based application that records, stores, analyzes, and visualizes weekly study sessions.

It uses Object-Oriented Programming, CSV file handling, NumPy, Pandas, and Matplotlib to help users understand their study patterns.

## 2. Features

- Menu-driven interface with five options.
- Add and save study sessions.
- View previously saved sessions.
- Store records persistently in a CSV file.
- Calculate total, average, and longest study time using NumPy.
- Group study time by subject and day using Pandas.
- Generate a subject-wise bar chart and a day-wise line chart.
- Handle invalid inputs and missing files using exception handling.

## 3. Technologies Used

- Python 3
- CSV module
- NumPy
- Pandas
- Matplotlib

## 4. Project Structure

```text
Weekly_Study_Tracker/
├── main.py
├── study_log.csv
├── requirements.txt
├── README.md
├── .gitignore
└── charts/
    ├── subject_chart.png
    └── daily_chart.png
```

## 5. Installation and Execution

Clone the repository:

```bash
git clone https://github.com/GraceDaw/Weekly_Study_Tracker.git
cd Weekly_Study_Tracker
```

Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
python main.py
```

## 6. Sample Data and Analysis

The sample CSV contains 11 study sessions across three subjects and five different days.

Analysis results:

- Total study time: 623 minutes
- Average study time per session: 56.64 minutes
- Longest study session: 90 minutes
- Longest session subject: Python
- Longest session day: Wednesday

### Subject-wise totals

| Subject | Total Minutes |
|---|---:|
| Python | 318 |
| Physics | 170 |
| Mathematics | 135 |

### Day-wise totals

| Day | Total Minutes |
|---|---:|
| Monday | 105 |
| Tuesday | 158 |
| Wednesday | 150 |
| Thursday | 105 |
| Friday | 105 |

## 7. Charts and Observations

The application generates two visualizations:

1. `subject_chart.png` – Bar chart showing total study time by subject.
2. `daily_chart.png` – Line chart showing total study time by recorded day.

### Observations

1. Python received the highest study time with 318 minutes, followed by Physics with 170 minutes and Mathematics with 135 minutes.
2. Tuesday recorded the highest study time with 158 minutes, while Monday, Thursday, and Friday each recorded 105 minutes.

## 8. Testing

| Test Case | Expected Result | Status |
|---|---|---|
| Add a valid study session | Session saved to CSV | Passed |
| Invalid menu choice | Error message displayed | Passed |
| Non-numeric minutes input | ValueError handled | Passed |
| Missing CSV file | Clear error message displayed | Passed |
| View saved sessions | CSV records displayed | Passed |
| Study summary | Correct calculations displayed | Passed |
| Generate charts | Both PNG files generated | Passed |

## 9. Conclusion

The project demonstrates Python programming, object-oriented design, CSV file handling, data analysis, visualization, and exception handling.

It provides a simple way to maintain and analyze weekly study records.


## 9. Conclusion

The project demonstrates Python programming, object-oriented design, CSV file handling, data analysis,
