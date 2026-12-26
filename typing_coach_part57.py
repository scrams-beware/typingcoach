# === Stage 57: Тесты запросов ===
# Project: TypingCoach
from dataclasses import dataclass


@dataclass
class Exercise:
    title: str
    layout: str
    length: int
    difficulty: str


@dataclass
class Attempt:
    exercise_id: str
    wpm: float
    accuracy: float
    errors: int
    date: str


def filter_exercises(exercises, layout=None, difficulty=None, min_length=0, max_length=None):
    result = []
    for ex in exercises:
        if layout is not None and ex.layout != layout:
            continue
        if difficulty is not None and ex.difficulty != difficulty:
            continue
        if ex.length < min_length:
            continue
        if max_length is not None and ex.length > max_length:
            continue
        result.append(ex)
    return result


def sort_exercises(exercises, key="length", reverse=False):
    return sorted(exercises, key=lambda ex: getattr(ex, key), reverse=reverse)


def search_exercises(exercises, query):
    query_lower = query.lower()
    result = []
    for ex in exercises:
        if query_lower in ex.title.lower():
            result.append(ex)
    return result


def filter_attempts(attempts, min_wpm=0, max_wpm=None, min_accuracy=0.0, max_accuracy=1.0, min_errors=0, max_errors=None):
    result = []
    for att in attempts:
        if att.wpm < min_wpm:
            continue
        if max_wpm is not None and att.wpm > max_wpm:
            continue
        if att.accuracy < min_accuracy:
            continue
        if max_accuracy is not None and att.accuracy > max_accuracy:
            continue
        if att.errors < min_errors:
            continue
        if max_errors is not None and att.errors > max_errors:
            continue
        result.append(att)
    return result


def sort_attempts(attempts, key="wpm", reverse=True):
    return sorted(attempts, key=lambda a: a[key], reverse=reverse)


def search_attempts(attempts, query):
    query_lower = query.lower()
    result = []
    for att in attempts:
        if query_lower in att.exercise_id.lower():
            result.append(att)
    return result


def filter_and_sort_exercises(exercises, layout=None, difficulty=None, query=None, key="length", reverse=False):
    filtered = filter_exercises(exercises, layout=layout, difficulty=difficulty)
    if query is not None:
        filtered = search_exercises(filtered, query)
    return sort_exercises(filtered, key=key, reverse=reverse)


def filter_and_sort_attempts(attempts, min_wpm=0, max_wpm=None, query=None, key="wpm", reverse=True):
    filtered = filter_attempts(attempts, min_wpm=min_wpm, max_wpm=max_wpm)
    if query is not None:
        filtered = search_attempts(filtered, query)
    return sort_attempts(filtered, key=key, reverse=reverse)
