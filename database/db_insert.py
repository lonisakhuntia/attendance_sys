# db_insert.py
import psycopg2
import pandas as pd
from datetime import datetime
from .config import DB_CONFIG, CSV_FILE, OUTPUT_FILE, PRESENT_FILE, ABSENT_FILE

def insert_csv_to_db():
    print(f"📂 Reading CSV file at {datetime.now()}...")
    try:
        df = pd.read_csv(CSV_FILE)

        # Ensure student_id column exists
        if 'student_id' not in df.columns:
            raise ValueError("CSV must have a 'student_id' column!")

        # Remove duplicate rows in CSV before inserting
        df.drop_duplicates(subset=["student_id", "name", "datetime"], inplace=True)

        conn = psycopg2.connect(**DB_CONFIG)
        cur = conn.cursor()

        for _, row in df.iterrows():
            cur.execute("""
                INSERT INTO attendance (student_id, name, datetime, status)
                SELECT %s, %s, %s, %s
                WHERE NOT EXISTS (
                    SELECT 1 FROM attendance
                    WHERE student_id = %s AND name = %s AND datetime = %s
                )
            """, (
                row['student_id'], row['name'], row['datetime'], row['status'],
                row['student_id'], row['name'], row['datetime']
            ))

        conn.commit()

        # Fetch grouped data for reports
        cur.execute("""
            SELECT student_id, name, datetime, status, COUNT(*) as count
            FROM attendance
            GROUP BY student_id, name, datetime, status
            ORDER BY student_id
        """)
        grouped_data = cur.fetchall()

        grouped_df = pd.DataFrame(grouped_data, columns=["student_id", "name", "datetime", "status", "count"])
        grouped_df.to_csv(OUTPUT_FILE, index=False)

        # Save Present & Absent separately
        grouped_df[grouped_df['status'].str.lower() == 'present'].to_csv(PRESENT_FILE, index=False)
        grouped_df[grouped_df['status'].str.lower() == 'absent'].to_csv(ABSENT_FILE, index=False)

        print(f"✅ Data inserted & CSV files saved: '{OUTPUT_FILE}', '{PRESENT_FILE}', '{ABSENT_FILE}'")

        cur.close()
        conn.close()

    except Exception as e:
        print(f"❌ Error: {e}")

# ✅ Alias available whether imported or run directly
insert_data = insert_csv_to_db
if __name__ == "__main__":
    insert_csv_to_db()
   
