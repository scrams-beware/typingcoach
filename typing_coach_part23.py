# === Stage 23: Скорость и точность ===
# Project: TypingCoach
from datetime import datetime


class Exercise:
    def __init__(self, name, layout, length, difficulty):
        self.name = name
        self.layout = layout
        self.length = length
        self.difficulty = difficulty


class Attempt:
    def __init__(self, exercise, text, typed_text, elapsed_seconds):
        self.exercise = exercise
        self.text = text
        self.typed_text = typed_text
        self.elapsed_seconds = elapsed_seconds

    def accuracy(self):
        if not self.text:
            return 1.0
        correct = sum(1 for a, e in zip(self.typed_text, self.text) if a == e)
        return correct / len(self.text)

    def wpm(self):
        words = len(self.text.split())
        minutes = self.elapsed_seconds / 60.0
        if minutes <= 0:
            return 0.0
        return words / minutes / 5.0


def calculate_attempt_metrics(attempt):
    accuracy = attempt.accuracy()
    wpm = attempt.wpm()
    return accuracy, wpm


def build_sample_exercise(name="Sample", layout="qwerty", length=50, difficulty="easy"):
    return Exercise(name=name, layout=layout, length=length, difficulty=difficulty)


def build_sample_attempt(exercise, text, typed_text, elapsed_seconds):
    return Attempt(exercise=exercise, text=text, typed_text=typed_text,
                   elapsed_seconds=elapsed_seconds)


def demo():
    exercise = build_sample_exercise()
    text = "The quick brown fox jumps over the lazy dog again and again."
    typed_text = "The quic brown fox jumps over the lazy dog again and agai."
    elapsed = 30.0
    attempt = build_sample_attempt(exercise, text, typed_text, elapsed)
    accuracy, wpm = calculate_attempt_metrics(attempt)
    print("Accuracy:", round(accuracy * 100, 2), "%")
    print("Speed (WPM):", round(wpm, 1))


if __name__ == "__main__":
    demo()
