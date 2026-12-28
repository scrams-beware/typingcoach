# === Stage 59: Проверки на случайных данных ===
# Project: TypingCoach
import random

SEED = 12345
EXERCISE_COUNT = 20


def generate_exercises(count):
    exercises = []
    layouts = ("qwerty", "azerty", "dvorak")
    difficulties = ("easy", "medium", "hard")
    lengths = (50, 100, 150, 200)
    random.seed(SEED)
    for i in range(count):
        name = "exercise_{}".format(i)
        layout = random.choice(layouts)
        length = random.choice(lengths)
        difficulty = random.choice(difficulties)
        exercises.append({
            "id": name,
            "name": name,
            "layout": layout,
            "length": length,
            "difficulty": difficulty,
        })
    return exercises


def generate_attempts(exercise, count):
    attempts = []
    base_wpm = {"easy": 40, "medium": 70, "hard": 100}
    base_accuracy = {"easy": 98, "medium": 94, "hard": 90}
    for j in range(count):
        wpm = base_wpm[exercise["difficulty"]] + random.randint(-15, 15)
        accuracy = base_accuracy[exercise["difficulty"]] + random.randint(-5, 5)
        errors = int(exercise["length"] * (100 - accuracy) / 100)
        attempts.append({
            "id": "attempt_{}_{}".format(exercise["id"], j),
            "exercise_id": exercise["id"],
            "wpm": max(0, wpm),
            "accuracy": max(0, min(100, accuracy)),
            "errors": max(0, errors),
            "length": exercise["length"],
        })
    return attempts


def filter_by_difficulty(attempts, difficulty):
    result = [a for a in attempts if a["difficulty"] == difficulty]
    return result


def filter_by_layout(exercises, layout):
    result = [e for e in exercises if e["layout"] == layout]
    return result


def filter_by_length_range(exercises, min_length, max_length):
    result = [e for e in exercises if min_length <= e["length"] <= max_length]
    return result


def average_wpm(attempts):
    if not attempts:
        return 0.0
    total = sum(a["wpm"] for a in attempts)
    return total / len(attempts)


def average_accuracy(attempts):
    if not attempts:
        return 0.0
    total = sum(a["accuracy"] for a in attempts)
    return total / len(attempts)


def total_errors(exercise):
    attempts = [a for a in generate_attempts(exercise, EXERCISE_COUNT)]
    return sum(a["errors"] for a in attempts)


def build_dataset():
    exercises = generate_exercises(EXERCISE_COUNT)
    attempts = []
    for exercise in exercises:
        attempts.extend(generate_attempts(exercise, EXERCISE_COUNT))
    return exercises, attempts


if __name__ == "__main__":
    exercises, attempts = build_dataset()
    print("Total exercises: {}".format(len(exercises)))
    print("Total attempts: {}".format(len(attempts)))
    print("Average WPM: {}".format(average_wpm(attempts)))
    print("Average accuracy: {}".format(average_accuracy(attempts)))
    easy = filter_by_difficulty(attempts, "easy")
    print("Easy average WPM: {}".format(average_wpm(easy)))
