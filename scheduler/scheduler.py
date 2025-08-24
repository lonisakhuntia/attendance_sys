import sys, os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from apscheduler.schedulers.background import BackgroundScheduler
from datetime import datetime, time, timedelta
import time as t
from database import db_insert   # ✅ now Python will find it

# Working hours (9:00 AM - 11:00 AM)
START_TIME = time(9, 0, 0)
END_TIME   = time(11, 0, 0)

scheduler = None

def scheduled_job():
    now = datetime.now().time()

    if START_TIME <= now <= END_TIME:
        print(f"⏳ Running insert at {datetime.now()}")
        db_insert.insert_data()
    else:
        print(f"🛑 Time over ({now}), stopping scheduler...")
        scheduler.shutdown(wait=False)

def start_scheduler():
    global scheduler
    scheduler = BackgroundScheduler()
    scheduler.add_job(scheduled_job, 'interval', minutes=5)  # run every 5 minutes
    scheduler.start()
    print(f"✅ Scheduler started at {datetime.now()}")

if __name__ == "__main__":
    while True:
        now = datetime.now()
        today_start = datetime.combine(now.date(), START_TIME)
        today_end   = datetime.combine(now.date(), END_TIME)

        # Start scheduler between 9:00 and 11:00
        if today_start <= now <= today_end:
            if not scheduler or not scheduler.running:
                start_scheduler()

        # If past 11:00, sleep until next day 9:00
        if now > today_end:
            tomorrow_start = today_start + timedelta(days=1)
            sleep_time = (tomorrow_start - now).total_seconds()
            print(f"🌙 Sleeping until {tomorrow_start}...")
            t.sleep(sleep_time)

        t.sleep(30)  # check every 30 seconds
