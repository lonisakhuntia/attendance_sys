# attendance_api/models.py

from pydantic import BaseModel, field_validator
from datetime import date

class DateRange(BaseModel):
    start_date: date
    end_date: date

    # ✅ Pydantic v2 style validator
    @field_validator("end_date")
    def check_order(cls, v, info):
        sd = info.data.get("start_date")   # Access previously set fields
        if sd and v < sd:
            raise ValueError("end_date must be after or equal to start_date")
        return v

