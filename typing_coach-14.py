# === Stage 14: Статусы записей ===
# Project: TypingCoach
from enum import Enum, auto


class ExerciseStatus(Enum):
    DRAFT = auto()
    READY = auto()
    ACTIVE = auto()
    PAUSED = auto()
    COMPLETED = auto()
    ARCHIVED = auto()


class AttemptStatus(Enum):
    IN_PROGRESS = auto()
    FINISHED = auto()
    CANCELLED = auto()


_TRANSITIONS = {
    ExerciseStatus.DRAFT: {ExerciseStatus.READY},
    ExerciseStatus.READY: {ExerciseStatus.ACTIVE, ExerciseStatus.PAUSED, ExerciseStatus.ARCHIVED},
    ExerciseStatus.ACTIVE: {ExerciseStatus.PAUSED, ExerciseStatus.COMPLETED, ExerciseStatus.ARCHIVED},
    ExerciseStatus.PAUSED: {ExerciseStatus.ACTIVE, ExerciseStatus.COMPLETED, ExerciseStatus.ARCHIVED, ExerciseStatus.DRAFT},
    ExerciseStatus.COMPLETED: {ExerciseStatus.ARCHIVED},
    ExerciseStatus.ARCHIVED: set(),
}


def can_transition(current, target):
    return target in _TRANSITIONS.get(current, set())


def transitions_from(status):
    return sorted(_TRANSITIONS.get(status, set()), key=lambda s: s.name)
