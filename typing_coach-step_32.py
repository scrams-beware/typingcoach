# === Stage 32: Экспорт в JSON ===
# Project: TypingCoach
import json


class Exercise:
    def __init__(self, title, layout, length, difficulty):
        self.title = title
        self.layout = layout
        self.length = length
        self.difficulty = difficulty

    def to_dict(self):
        return {
            "title": self.title,
            "layout": self.layout,
            "length": self.length,
            "difficulty": self.difficulty,
        }


class Attempt:
    def __init__(self, exercise, text, wpm, accuracy, errors):
        self.exercise = exercise
        self.text = text
        self.wpm = wpm
        self.accuracy = accuracy
        self.errors = errors

    def to_dict(self):
        return {
            "exercise": self.exercise.to_dict(),
            "text": self.text,
            "wpm": self.wpm,
            "accuracy": self.accuracy,
            "errors": self.errors,
        }


def export_progress(attempts, indent=4, sort_keys=True):
    payload = [attempt.to_dict() for attempt in attempts]
    return json.dumps(payload, indent=indent, sort_keys=sort_keys)


if __name__ == "__main__":
    sample_exercise = Exercise(
        title="QWERTY Basics",
        layout="qwerty",
        length=500,
        difficulty="easy",
    )
    sample_attempt = Attempt(
        exercise=sample_exercise,
        text="the quick brown fox",
        wpm=62,
        accuracy=97.3,
        errors=3,
    )
    print(export_progress([sample_attempt]))
