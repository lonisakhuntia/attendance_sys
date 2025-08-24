# services/report_service.py
import os
import pandas as pd
from openpyxl import load_workbook
from openpyxl.styles import NamedStyle
from attendance_api.db import get_connection
from attendance_api.config import EXPORT_DIR


def fetch_attendance_between(start_date, end_date):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        """
        SELECT id, student_id, name, datetime, status
        FROM attendance
        WHERE datetime >= %s AND datetime <= %s
        ORDER BY datetime, student_id;
        """,
        (start_date, end_date),
    )
    rows = cur.fetchall()
    cur.close()
    conn.close()
    return rows


def export_to_excel(rows, start_date, end_date):
    if not rows:
        return None, None

    os.makedirs(EXPORT_DIR, exist_ok=True)
    df = pd.DataFrame(rows, columns=["id", "student_id", "name", "datetime", "status"])

    # ✅ Convert datetime column properly
    if "datetime" in df.columns:
        df["datetime"] = pd.to_datetime(df["datetime"], errors="coerce")

    # File path
    filename = f"attendance_{start_date}_to_{end_date}.xlsx"
    filepath = os.path.join(EXPORT_DIR, filename)

    # Write with Pandas first
    df.to_excel(filepath, index=False, engine="openpyxl")

    # Re-open with openpyxl to format datetime & append total
    wb = load_workbook(filepath)
    ws = wb.active

    # Define a datetime style
    date_style = NamedStyle(name="datetime_style", number_format="DD-MM-YYYY HH:MM")

    # Find datetime column index
    datetime_col = None
    for idx, cell in enumerate(ws[1], start=1):
        if cell.value == "datetime":
            datetime_col = idx
            break

    if datetime_col:
        for row in ws.iter_rows(min_row=2, min_col=datetime_col, max_col=datetime_col):
            for cell in row:
                if cell.value:
                    cell.style = date_style

    # ✅ Add summary row at bottom
    ws.append(["", "", "", "", f"Total Rows: {len(df)}"])

    wb.save(filepath)

    return filepath, filename

