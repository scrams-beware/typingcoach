# === Stage 66: Демонстрационный сценарий ===
# Project: TypingCoach
def demo():
    from typing_coach import Exercise, Attempt, WPM

    exercises = [
        Exercise("home_row", "qwerty", 20, "easy"),
        Exercise("words", "qwerty", 100, "medium"),
        Exercise("numbers", "qwerty", 50, "hard"),
    ]

    selected = exercises[1]
    print("Selected exercise:", selected.title)

    attempts = [
        Attempt(selected, 80, 2, 30),
        Attempt(selected, 95, 1, 12),
    ]

    total_errors = sum(a.errors for a in attempts)
    best_wpm = max(a.wpm for a in attempts)

    print(f"Total attempts: {len(attempts)}")
    print(f"Total errors: {total_errors}")
    print(f"Best speed: {best_wpm} wpm")

    for attempt in attempts:
        print(attempt)

    print("Progress:", selected.progress(attempts))
    print("Demo finished successfully.")
