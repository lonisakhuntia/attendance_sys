# db.py
import psycopg2
from attendance_api.config import DB_CONFIG

def get_connection():
    return psycopg2.connect(**DB_CONFIG)
