# === Stage 30: Рекомендации ===
# Project: TypingCoach
from dataclasses import dataclass, field
from typing import List, Optional, Dict, Any


@dataclass
class UserStats:
    total_attempts: int = 0
    total_words: int = 0
    total_errors: int = 0
    layouts_practiced: Dict[str, int] = field(default_factory=dict)
    difficulties_practiced: Dict[str, int] = field(default_factory=dict)


@dataclass
class Exercise:
    name: str
    layout: str
    length: int
    difficulty: str


def _layout_progress(stats: UserStats, layout: str) -> float:
    return stats.layouts_practiced.get(layout, 0)


def _difficulty_progress(stats: UserStats, difficulty: str) -> float:
    return stats.difficulties_practiced.get(difficulty, 0)


def _word_count(exercise: Exercise) -> int:
    return max(1, exercise.length // 10)


def recommend_next_action(stats: UserStats,
                          available_exercises: List[Exercise],
                          preferred_layout: Optional[str] = None,
                          preferred_difficulty: Optional[str] = None,
                          balance_ratio: float = 0.6) -> Optional[Exercise]:
    if not available_exercises:
        return None

    def score(exercise: Exercise) -> float:
        layout_score = 1 - _layout_progress(stats, exercise.layout)
        difficulty_score = 1 - _difficulty_progress(stats, exercise.difficulty)
        variety_score = 0.0

        if preferred_layout is not None and exercise.layout == preferred_layout:
            variety_score += balance_ratio
        if preferred_difficulty is not None and \
                exercise.difficulty == preferred_difficulty:
            variety_score += (1 - balance_ratio)

        return layout_score + difficulty_score + variety_score

    best_exercise = max(
        available_exercises,
        key=lambda ex: score(ex),
    )
    return best_exercise


def record_attempt(stats: UserStats,
                   exercise: Exercise,
                   words: int,
                   errors: int) -> None:
    stats.total_attempts += 1
    stats.total_words += words
    stats.total_errors += errors
    stats.layouts_practiced[exercise.layout] = _layout_progress(
        stats, exercise.layout) + 1
    stats.difficulties_practiced[exercise.difficulty] = \
        _difficulty_progress(stats, exercise.difficulty) + 1


def accuracy_from_stats(stats: UserStats) -> float:
    if stats.total_words == 0:
        return 100.0
    return (1 - stats.total_errors / stats.total_words) * 100.0


def build_exercise(name: str,
                   layout: str,
                   length: int,
                   difficulty: str) -> Exercise:
    return Exercise(name=name,
                    layout=layout,
                    length=length,
                    difficulty=difficulty)


def load_sample_exercises() -> List[Exercise]:
    return [
        build_exercise("Warm Up", "qwerty", 100, "easy"),
        build_exercise("Speed Run", "qwerty", 200, "medium"),
        build_exercise("Endurance", "qwerty", 300, "hard"),
        build_exercise("Dvorak Basics", "dvorak", 150, "medium"),
        build_exercise("Colemak Flow", "colemak", 150, "medium"),
    ]


def main() -> None:
    stats = UserStats()
    exercises = load_sample_exercises()

    for exercise in exercises:
        record_attempt(stats, exercise, exercise.length // 10,
                       max(0, exercise.length // 50))

    recommendation = recommend_next_action(stats, exercises)
    print("Recommended next exercise:", recommendation.name)
    print("Current accuracy: %.2f%%" % accuracy_from_stats(stats))
    print("Total attempts:", stats.total_attempts)


if __name__ == "__main__":
    main()
