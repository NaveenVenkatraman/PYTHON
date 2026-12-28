# Q2: Schedule a follow-up session (follow_up.py)
from datetime import date, timedelta

year = int(input("Year: "))
month = int(input("Month: "))
day = int(input("Day: "))
wait = int(input("Days to wait: "))

if wait < 0:
    print("Days to wait cannot be negative.")
else:
    follow_up = date(year, month, day) + timedelta(days=wait)
    print(follow_up.isoformat())  # YYYY-MM-DD
