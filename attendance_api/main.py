from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
import os

from attendance_api.models import DateRange
from attendance_api.services.report_service import fetch_attendance_between, export_to_excel

app = FastAPI(
    title="Attendance Reports",
    version="1.0.0",
    docs_url="/docs",   # Swagger UI available
    redoc_url=None      # Disable ReDoc
)

# ✅ Mount static folder (for index.html, CSS, JS)
app.mount("/static", StaticFiles(directory="attendance_api/static"), name="static")

# ✅ Serve the frontend HTML page
@app.get("/")
def serve_index():
    filepath = os.path.join(os.path.dirname(__file__), "static", "index.html")
    return FileResponse(filepath, media_type="text/html")

# ✅ Download Excel report
@app.post("/reports/attendance/download")
def download_attendance_report(dates: DateRange):
    try:
        rows = fetch_attendance_between(dates.start_date, dates.end_date)
        if not rows:
            raise HTTPException(status_code=404, detail="No records found in this date range.")

        filepath, filename = export_to_excel(rows, dates.start_date, dates.end_date)
        if not filepath:
            raise HTTPException(status_code=500, detail="Failed to export Excel file.")

        return FileResponse(
            path=filepath,
            filename=filename,
            media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# ✅ Preview row count before downloading
@app.post("/reports/attendance/preview")
def preview_attendance_report(dates: DateRange):
    try:
        rows = fetch_attendance_between(dates.start_date, dates.end_date)
        return JSONResponse({"count": len(rows)})
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))



