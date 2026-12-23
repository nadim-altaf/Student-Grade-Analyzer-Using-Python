# Student-Grade-Analyzer-Using-Python

A menu-driven Python program that analyzes student marks and reports academic performance.

## Features
- Marks input for five subjects, with validation
- Total, average, grade and pass/fail status
- Individual reports, search, update and delete by roll number
- Class summary with subject averages, rankings and CSV export
- Records saved automatically to `students.json`

## Grading rules
A student passes with at least 40 in every subject. Failed students get grade F.

| Average | Grade |
|---|---|
| 90 and above | A+ |
| 80 to below 90 | A |
| 70 to below 80 | B |
| 60 to below 70 | C |
| 50 to below 60 | D |
| 40 to below 50 | E |

## Run
    python grade_analyzer.py

Needs Python 3.6 or later and no extra libraries. In Google Colab, paste the code into a cell and run it.

Records are saved in the folder you run the program from. In Google Colab, they are lost when the runtime is reset.

## Screenshots
Sample output with made-up students.

### Main menu
![Main menu](screenshots/menu.png)

### Student report
![Student report](screenshots/report.png)

### Class summary
![Class summary](screenshots/summary.png)

### Rankings
![Rankings](screenshots/rankings.png)
