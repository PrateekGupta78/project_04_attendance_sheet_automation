# Attendance Sheet Automation 📊

This project automates cleaning of daily attendance data using Python and Pandas.

## Problem
Daily attendance data is messy and boring to clean manually.
Issues like:
- Blank names
- Extra spaces
- Duplicate entries

## Solution
This script:
- Reads CSV attendance data
- Removes extra spaces from names
- Deletes blank names
- Removes duplicate attendance (same person, same day)
- Counts total days present for each person

## Files
- attendance_raw.csv → raw attendance data
- attendance_cleaner.py → Python script
- attendance_clean.csv → final clean output

## Output
A clean attendance sheet with:
- Name
- Total days present

## Tools Used
- Python
- Pandas

## Use Case
Useful for:
- Office attendance
- HR work
- Freelancing projects
- Data cleaning tasks