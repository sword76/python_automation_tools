# NOTE: This script will run indefinitely, scheduling and executing jobs.
# Interrupt with Ctrl+C to stop.

import schedule
import time

def job():
    print("Делаю бэкап базы данных...")

schedule.every(10).minutes.do(job)
schedule.every().hour.do(job)
schedule.every().day.at("10:30").do(job)
schedule.every().monday.do(job)
schedule.every().wednesday.at("13:15").do(job)

print("Scheduler started. Press Ctrl+C to stop.")
while True:
    schedule.run_pending()
    time.sleep(1)