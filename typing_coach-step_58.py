# === Stage 58: Тесты импорта и экспорта ===
# Project: TypingCoach
import csv
import json
import io
from dataclasses import dataclass, asdict


@dataclass
class Exercise:
    title: str
    layout: str
    length: int
    difficulty: str


@dataclass
class Attempt:
    exercise_id: str
    words_per_minute: float
    errors: int
    accuracy: float


def exercise_to_dict(exercise: Exercise) -> dict:
    return asdict(exercise)


def attempt_to_dict(attempt: Attempt) -> dict:
    return asdict(attempt)


def exercise_from_dict(data: dict) -> Exercise:
    return Exercise(
        title=data["title"],
        layout=data["layout"],
        length=data["length"],
        difficulty=data["difficulty"],
    )


def attempt_from_dict(data: dict) -> Attempt:
    return Attempt(
        exercise_id=data["exercise_id"],
        words_per_minute=data["words_per_minute"],
        errors=data["errors"],
        accuracy=data["accuracy"],
    )


def export_json(exercises: list, attempts: list) -> str:
    payload = {
        "exercises": [exercise_to_dict(e) for e in exercises],
        "attempts": [attempt_to_dict(a) for a in attempts],
    }
    buffer = io.StringIO()
    json.dump(payload, buffer, indent=2, ensure_ascii=False)
    return buffer.getvalue()


def import_json(text: str) -> tuple:
    buffer = io.StringIO(text)
    payload = json.load(buffer)
    exercises = [exercise_from_dict(e) for e in payload["exercises"]]
    attempts = [attempt_from_dict(a) for a in payload["attempts"]]
    return exercises, attempts


def export_csv(exercises: list, attempts: list) -> str:
    buffer = io.StringIO()
    writer = csv.writer(buffer)
    writer.writerow(
        ["exercise_id", "title", "layout", "length", "difficulty"]
    )
    for exercise in exercises:
        writer.writerow(
            [
                exercise.title,
                exercise.layout,
                exercise.length,
                exercise.difficulty,
            ]
        )
    return buffer.getvalue()


def import_csv(text: str) -> list:
    buffer = io.StringIO(text)
    reader = csv.DictReader(buffer)
    exercises = []
    for row in reader:
        exercises.append(
            Exercise(
                title=row["title"],
                layout=row["layout"],
                length=int(row["length"]),
                difficulty=row["difficulty"],
            )
        )
    return exercises
