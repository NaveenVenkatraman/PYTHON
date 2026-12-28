import random

QUESTIONS = [
    "What keyword loads a module?",
    "Which module has the ceil() function?",
    "What file marks a regular package?",
    "How do you give a module an alias?",
    "Which function picks one random item from a list?",
    "Which class in pathlib represents a file path?",
    "Which module reads CSV files?",
    "What does len() return?",
]


def pick_questions():
    return random.sample(QUESTIONS, 3)
