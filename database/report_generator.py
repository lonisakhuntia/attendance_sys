# report_generator.py
import psycopg2
import pandas as pd
from config import DB_CONFIG, OUTPUT_FILE, PRESENT_FILE, ABSENT_FILE

def generate_reports():
    try:
        conn = psycopg2.connect(**DB_CONFIG)
        cur = conn.cursor()

        cur.execute("""
            SELECT student_id, name, datetime, status, COUNT(*) as count
            FROM attendance
            GROUP BY student_id, name, datetime, status
            ORDER BY student_id, datetime
        """)
        data = cur.fetchall()

        grouped_df = pd.DataFrame(data, columns=["student_id", "name", "datetime", "status", "count"])
        grouped_df.to_csv(OUTPUT_FILE, index=False)

        present_df = grouped_df[grouped_df['status'].str.lower() == 'present']
        absent_df = grouped_df[grouped_df['status'].str.lower() == 'absent']

        present_df.to_csv(PRESENT_FILE, index=False)
        absent_df.to_csv(ABSENT_FILE, index=False)

        cur.close()
        conn.close()

        print(f"✅ Reports generated: {OUTPUT_FILE}, {PRESENT_FILE}, {ABSENT_FILE}")

    except Exception as e:
        print(f"❌ Error generating reports: {e}")

if __name__ == "__main__":
    generate_reports()