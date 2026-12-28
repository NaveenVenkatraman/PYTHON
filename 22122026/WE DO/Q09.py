# Q9: Matching function names (main.py)
import reports.sales as sales_report
import reports.attendance as attendance_report

print("Total sales:", sales_report.summary([250, 400, 150]))
print("Attendance count:", attendance_report.summary(["E01", "E02", "E03", "E04"]))

# Both modules define summary(). Each alias points to a different module,
# so sales_report.summary and attendance_report.summary stay separate.
# "from ... import summary" twice would make the second replace the first.
