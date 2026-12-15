"""Intermediate Python project: Multiple-choice quiz with scoring."""
import random

QUESTIONS = [
    {"question": "Which data type is immutable in Python?",
     "options": ["A. list", "B. dictionary", "C. tuple", "D. set"], "answer": "C"},
    {"question": "Which keyword is used to define a function?",
     "options": ["A. function", "B. def", "C. fun", "D. define"], "answer": "B"},
    {"question": "What does len([2, 4, 6]) return?",
     "options": ["A. 2", "B. 3", "C. 6", "D. 12"], "answer": "B"},
    {"question": "Which mode opens a file for appending?",
     "options": ["A. r", "B. w", "C. a", "D. x"], "answer": "C"},
    {"question": "Which collection stores unique values?",
     "options": ["A. list", "B. tuple", "C. set", "D. string"], "answer": "C"},
    {"question": "What is the result of 3 ** 2?",
     "options": ["A. 6", "B. 9", "C. 8", "D. 5"], "answer": "B"},
]

def run_quiz():
    questions = QUESTIONS.copy()
    random.shuffle(questions)
    score = 0
    for number, item in enumerate(questions, start=1):
        print(f"\nQ{number}. {item['question']}")
        for option in item["options"]:
            print(option)
        answer = input("Your answer (A/B/C/D): ").strip().upper()
        if answer == item["answer"]:
            print("Correct!")
            score += 1
        else:
            print(f"Incorrect. Correct answer: {item['answer']}")
    print(f"\nFinal score: {score}/{len(questions)}")
    print(f"Percentage: {score / len(questions) * 100:.1f}%")

if __name__ == "__main__":
    print("=== PYTHON KNOWLEDGE QUIZ ===")
    run_quiz()
