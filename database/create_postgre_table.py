import psycopg2

conn = psycopg2.connect(
    host="localhost",
    database="postgres",
    user="postgres",
    password="pini-postgres123"
)
cur = conn.cursor()
cur.execute("""
        CREATE TABLE IF NOT EXISTS attendance (
            id SERIAL PRIMARY KEY,
            name VARCHAR(50),
            datetime TIMESTAMP,
            status VARCHAR(20)
        )
    """)

cur.execute("""
    ALTER TABLE attendance
    ADD COLUMN IF NOT EXISTS student_id VARCHAR(20);
""")

conn.commit()
cur.close()
conn.close()
print("✅ student_id column added to table.")