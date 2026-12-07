# === Stage 28: Взвешенный рейтинг ===
# Project: TypingCoach
from __future__ import annotations


class ExerciseRating:
    """Weighted composite score for an exercise.

    Combines several indicator components into a single rating using
    configurable weights. All weights are non-negative and the sum of
    weights must be positive.
    """

    def __init__(self, weights: dict[str, float]) -> None:
        self.weights = dict(weights)
        weight_sum = sum(self.weights.values())
        if weight_sum <= 0:
            raise ValueError("weights sum must be positive")
        self.weight_sum = weight_sum

    def add_component(self, name: str, weight: float) -> ExerciseRating:
        if weight < 0:
            raise ValueError("weights must be non-negative")
        new_weights = {**self.weights, name: weight}
        return ExerciseRating(new_weights)

    def set_weight(self, name: str, weight: float) -> ExerciseRating:
        if weight < 0:
            raise ValueError("weights must be non-negative")
        new_weights = dict(self.weights)
        new_weights[name] = weight
        return ExerciseRating(new_weights)

    def remove_component(self, name: str) -> ExerciseRating:
        new_weights = {k: v for k, v in self.weights.items() if k != name}
        return ExerciseRating(new_weights)

    def score(self, indicators: dict[str, float]) -> float:
        if not self.weights:
            return 0.0
        weighted = 0.0
        for name, weight in self.weights.items():
            value = indicators.get(name, 0.0)
            weighted += weight * value
        return weighted / self.weight_sum

    def weight_for(self, name: str) -> float:
        return self.weights.get(name, 0.0)

    def normalized_weights(self) -> dict[str, float]:
        if self.weight_sum <= 0:
            return {}
        return {name: weight / self.weight_sum for name, weight in self.weights.items()}

    def __add__(self, other: ExerciseRating) -> ExerciseRating:
        if not isinstance(other, ExerciseRating):
            return NotImplemented
        merged = {**self.weights, **other.weights}
        return ExerciseRating(merged)

    def __str__(self) -> str:
        parts = ", ".join(f"{name}={weight:g}" for name, weight in self.weights.items())
        return f"ExerciseRating({parts}, sum={self.weight_sum:g})"

    def __repr__(self) -> str:
        return f"ExerciseRating(weights={self.weights!r})"

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, ExerciseRating):
            return NotImplemented
        return self.weights == other.weights
