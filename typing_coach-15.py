# === Stage 15: Смена статуса ===
# Project: TypingCoach
from dataclasses import dataclass, field
from enum import Enum
from typing import Optional


class ExerciseStatus(str, Enum):
    ACTIVE = "active"
    COMPLETED = "completed"
    FAILED = "failed"


@dataclass
class Exercise:
    title: str
    layout: str
    length: int
    difficulty: str
    status: ExerciseStatus = ExerciseStatus.ACTIVE
    attempts: int = 0
    best_wpm: Optional[int] = None
    total_errors: int = 0
    history: list = field(default_factory=list)


class StatusTransitionError(Exception):
    def __init__(self, from_status: ExerciseStatus, to_status: ExerciseStatus, reason: str):
        self.from_status = from_status
        self.to_status = to_status
        self.reason = reason
        message = f"Cannot transition from {from_status.value!r} to {to_status.value!r}: {reason}"
        super().__init__(message)


_TRANSITIONS = {
    (ExerciseStatus.ACTIVE, ExerciseStatus.COMPLETED): "success",
    (ExerciseStatus.ACTIVE, ExerciseStatus.FAILED): "abandonment",
    (ExerciseStatus.ACTIVE, ExerciseStatus.ACTIVE): "restart",
}


def is_transition_allowed(from_status: ExerciseStatus, to_status: ExerciseStatus) -> bool:
    return (from_status, to_status) in _TRANSITIONS


def record_transition(
    exercise: Exercise,
    to_status: ExerciseStatus,
    reason: str,
) -> ExerciseStatus:
    from_status = exercise.status
    if not is_transition_allowed(from_status, to_status):
        raise StatusTransitionError(from_status, to_status, reason)
    exercise.status = to_status
    exercise.attempts += 1
    exercise.history.append((from_status.value, to_status.value, reason))
    return to_status


def apply_attempt_result(exercise: Exercise, wpm: Optional[int], errors: int) -> None:
    exercise.total_errors += errors
    if wpm is not None and (exercise.best_wpm is None or wpm > exercise.best_wpm):
        exercise.best_wpm = wpm
