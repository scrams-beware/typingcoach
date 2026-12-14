# === Stage 40: Карточка записи ===
# Project: TypingCoach
from dataclasses import dataclass


@dataclass
class Attempt:
    started_at: float
    finished_at: float
    correct: int
    incorrect: int
    wpm: float
    acc: float


@dataclass
class Exercise:
    title: str
    layout: str
    length: int
    difficulty: str
    attempts: list[Attempt]


def build_sample_exercise() -> Exercise:
    attempts = [
        Attempt(
            started_at=0.0,
            finished_at=24.0,
            correct=190,
            incorrect=8,
            wpm=50.0,
            acc=96.0,
        ),
        Attempt(
            started_at=0.0,
            finished_at=21.0,
            correct=195,
            incorrect=5,
            wpm=57.0,
            acc=97.0,
        ),
    ]
    return Exercise(
        title="lorem ipsum dolor",
        layout="QWERTY",
        length=300,
        difficulty="easy",
        attempts=attempts,
    )


def best_attempt(exercise: Exercise) -> Attempt | None:
    if not exercise.attempts:
        return None
    return max(exercise.attempts, key=lambda a: a.wpm)


def average_wpm(exercise: Exercise) -> float:
    if not exercise.attempts:
        return 0.0
    return sum(a.wpm for a in exercise.attempts) / len(exercise.attempts)


def render_card(exercise: Exercise) -> str:
    best = best_attempt(exercise)
    avg = average_wpm(exercise)
    lines = [f"[{exercise.title}] ({exercise.difficulty}, {exercise.layout})"]
    lines.append(f"length: {exercise.length} chars")
    lines.append(f"attempts: {len(exercise.attempts)}")
    if best is not None:
        lines.append(f"best: {best.wpm:.1f} wpm, {best.acc:.1f}% acc")
    lines.append(f"avg: {avg:.1f} wpm")
    return "\n".join(lines)
