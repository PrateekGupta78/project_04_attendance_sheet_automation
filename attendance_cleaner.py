import pandas as pd

# CSV Reading
df = pd.read_csv("attendance_raw.csv")

# Name Cleaning
df["name"] = df["name"].str.strip()
df["name"] = df["name"].str.lower()

# Blank Names Cleaning
df = df.dropna(subset=["name"])
df = df[df["name"] != ""]

# Duplicate attendance Cleaning
df = df.drop_duplicates(subset=["name", "date"])

# Count the Attendance
attendance_count = df.groupby("name").size().reset_index(name="total_days_present")

# Saving clean data
attendance_count.to_csv("attendance_clean.csv", index=False)

print("Attendance cleaned successfully")
