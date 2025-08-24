# config.py

DB_CONFIG = {
    "host": "localhost",
    "database": "postgres",
    "user": "postgres",
    "password": "pini-postgres123"
}

# CSV file paths
CSV_FILE = "data/attendance_data.csv"       # Input file
OUTPUT_FILE = "grouped_attendance.csv" # Grouped output
PRESENT_FILE = "present_attendance.csv" # Present only
ABSENT_FILE = "absent_attendance.csv"   # Absent only

# Scheduler settings
RUN_LIMIT = 6  # Runs (6 × 10 seconds = 1 minute)
