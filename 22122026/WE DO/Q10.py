# Q10: CSV summary as a package (main.py)
# Run this from the project folder.
import session_tools.reader
import session_tools.totals

for filename in ["data/empty.csv", "data/sessions.csv"]:
    rows = session_tools.reader.load_sessions(filename)
    total = session_tools.totals.total_registered(rows)

    print(filename)
    for row in rows:
        print(" ", row["session"], row["registered"])
    print("  Total registered:", total)
