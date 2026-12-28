# Q4: Quiz package (main.py)
from quiz_tools import questions, scoring

for number, question in enumerate(questions.pick_questions(), start=1):
    print(f"{number}. {question}")

correct = int(input("Correct answers = "))

if 0 <= correct <= 3:
    print("Score =", scoring.score(correct))
else:
    print("Enter a number from 0 to 3.")
