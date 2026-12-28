
from datetime import date


def format_event(year, month, day):
    event = date(year, month, day)
    return event.strftime("%A, %d %b %Y")


print(format_event(2026, 8, 18))
print(format_event(2028, 2, 29))  
