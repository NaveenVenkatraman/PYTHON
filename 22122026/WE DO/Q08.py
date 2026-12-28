# Q8: Build a regular package (main.py)
import library_tools.loans
import library_tools.members

print(library_tools.members.member_label("S101", "Anu"))
print("Student loan days:", library_tools.loans.loan_days("student"))

print(library_tools.members.member_label("T201", "Ravi"))
print("Staff loan days:", library_tools.loans.loan_days("staff"))
