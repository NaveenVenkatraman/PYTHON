
waiting_visitors = int(input())
open_counters = int(input())

action_taken = False

if waiting_visitors > 10:
    print("Open another counter")
    action_taken = True

if open_counters == 0:
    print("Call a supervisor")
    action_taken = True

if not action_taken:
    print("No action needed")
#neither applies print no action