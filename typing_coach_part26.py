# === Stage 26: Сравнение периодов ===
# Project: TypingCoach
from __future__ import annotations

from dataclasses import dataclass
from typing import List, Dict, Any


@dataclass(frozen=True)
class PeriodMetrics:
    """Aggregated typing metrics for a single attempt period."""
    words_per_minute: float
    error_count: int
    total_keystrokes: int
    accuracy: float


@dataclass
class PeriodComparison:
    """Result of comparing two attempt periods."""
    faster_period: str
    more_accurate_period: str
    wpm_difference: float
    error_difference: int
    accuracy_gap: float


def compare_periods(period_a: PeriodMetrics, period_b: PeriodMetrics) -> PeriodComparison:
    """Compare two attempt periods by key indicators.

    The comparison is based on words per minute, error count and accuracy.
    The period with the higher WPM is considered faster, the period with
    the lower error count is considered more accurate.
    """
    wpm_difference = period_a.words_per_minute - period_b.words_per_minute
    error_difference = period_a.error_count - period_b.error_count
    accuracy_gap = period_a.accuracy - period_b.accuracy

    faster_period = "a" if period_a.words_per_minute >= period_b.words_per_minute else "b"
    more_accurate_period = (
        "a"
        if period_a.error_count <= period_b.error_count
        else "b"
    )

    return PeriodComparison(
        faster_period=faster_period,
        more_accurate_period=more_accurate_period,
        wpm_difference=round(wpm_difference, 2),
        error_difference=error_difference,
        accuracy_gap=round(accuracy_gap, 2),
    )


def summarize_comparison(
    period_a: PeriodMetrics,
    period_b: PeriodMetrics,
    labels: Dict[str, str],
) -> List[str]:
    """Build a human readable list of comparison lines."""
    comparison = compare_periods(period_a, period_b)
    lines: List[str] = []

    faster = labels[comparison.faster_period]
    lines.append(f"Faster: {faster} by {comparison.wpm_difference} WPM")

    if comparison.error_difference >= 0:
        lines.append(f"More errors: {b_labels(comparison, period_a)}")
    else:
        lines.append(f"More errors: {a_labels(comparison, period_b)}")

    more_accurate = labels[comparison.more_accurate_period]
    lines.append(f"More accurate: {more_accurate}")
    lines.append(f"Accuracy gap: {comparison.accuracy_gap}%.")

    return lines


def _b_labels(comparison: PeriodComparison, period_a: PeriodMetrics) -> str:
    return f"Period a has {comparison.error_difference} more error(s)."


def _a_labels(comparison: PeriodComparison, period_b: PeriodMetrics) -> str:
    return f"Period b has {comparison.error_difference} more error(s)."


if __name__ == "__main__":
    first_attempt = PeriodMetrics(
        words_per_minute=42.0,
        error_count=18,
        total_keystrokes=360,
        accuracy=0.95,
    )
    second_attempt = PeriodMetrics(
        words_per_minute=55.0,
        error_count=9,
        total_keystrokes=440,
        accuracy=0.98,
    )

    labels = {"a": "First attempt", "b": "Second attempt"}
    for line in summarize_comparison(first_attempt, second_attempt, labels):
        print(line)
