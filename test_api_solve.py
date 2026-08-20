import requests
import json
from src.solver.code_solver import CANONICAL_SOLUTIONS

# User token from Elements of AI login
ACCESS_TOKEN = "ViL6ZwUR_w3iD7cp4VO7ZpO36L4si7318g2Qx3Z7iXk"

headers = {
    "Authorization": f"Bearer {ACCESS_TOKEN}",
    "Content-Type": "application/json",
    "User-Agent": "Mozilla/5.0"
}

def test_api():
    # 1. Get current user
    res = requests.get("https://tmc.mooc.fi/api/v8/users/current", headers=headers)
    print("User Status:", res.status_code, res.json().get('email'))

    # 2. Get exercise details for Exercise 1 (id: 101369)
    res_ex = requests.get("https://tmc.mooc.fi/api/v8/exercises/101369", headers=headers)
    print("Ex1 Status:", res_ex.status_code, res_ex.json().get('name') if res_ex.status_code == 200 else res_ex.text)

    # 3. Check quizzes API for Exercise 1 Beginner (quiz id: 1e4af21e-7734-5282-a070-cc464a376e81)
    quiz_id = "1e4af21e-7734-5282-a070-cc464a376e81"
    res_quiz = requests.get(f"https://quizzes.mooc.fi/api/v2/widget/quizzes/{quiz_id}", headers=headers)
    print("Quiz 1 Status:", res_quiz.status_code)
    if res_quiz.status_code == 200:
        quiz_data = res_quiz.json()
        print("Quiz title:", quiz_data.get('title'))
        print("Quiz items:", len(quiz_data.get('items', [])))
        for item in quiz_data.get('items', []):
            print("  Item:", item.get('id'), item.get('title'), [opt.get('title') for opt in item.get('options', [])])

if __name__ == "__main__":
    test_api()
