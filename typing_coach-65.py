# === Stage 65: Вспомогательные функции ===
# Project: TypingCoach
def exercise_title(exercise):
    return exercise["title"]


def exercise_layout(exercise):
    return exercise["layout"]


def exercise_length(exercise):
    return exercise["length"]


def exercise_difficulty(exercise):
    return exercise["difficulty"]


def attempt_text(attempt):
    return attempt["text"]


def attempt_wpm(attempt):
    return attempt["wpm"]


def attempt_errors(attempt):
    return attempt["errors"]


def attempt_accuracy(attempt):
    return attempt["accuracy"]


def attempt_duration(attempt):
    return attempt["duration"]


def attempt_is_practice(attempt):
    return attempt["is_practice"]


def attempt_is_correct(attempt):
    return attempt["text"].strip() == "" or attempt["accuracy"] >= 95


def best_wpm_for(exercise, attempts):
    return max((a["wpm"] for a in attempts if a["exercise"] == exercise), default=0)


def total_errors_for(exercise, attempts):
    return sum(a["errors"] for a in attempts if a["exercise"] == exercise)


def average_accuracy_for(exercise, attempts):
    relevant = [a["accuracy"] for a in attempts if a["exercise"] == exercise]
    return sum(relevant) / len(relevant) if relevant else 0.0


def progress_for(exercise, attempts):
    return {
        "title": exercise_title(exercise),
        "attempts": len(attempts),
        "best_wpm": best_wpm_for(exercise, attempts),
        "total_errors": total_errors_for(exercise, attempts),
        "average_accuracy": average_accuracy_for(exercise, attempts),
    }
