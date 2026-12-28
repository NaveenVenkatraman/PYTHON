# Q1: Estimate workshop materials (estimate.py)
import math as m

participants = int(input("Participants = "))

if participants < 0:
    print("Participant count cannot be negative.")
else:
    print("Packs needed =", m.ceil(participants / 6))
