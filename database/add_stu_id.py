import pandas as pd

CSV_FILE = "data/attendance_data.csv"

# Read your CSV
df = pd.read_csv(CSV_FILE)

# Add the new 'student_id' column
# If you already know the IDs, you can set them manually
# For now, let's generate IDs based on index
df['student_id'] = ['S' + str(i+1).zfill(3) for i in range(len(df))]

# Save back to CSV
df.to_csv(CSV_FILE, index=False)

print("✅ 'student_id' column added to CSV!")
