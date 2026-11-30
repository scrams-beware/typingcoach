# === Stage 17: Общая сводка ===
# Project: TypingCoach
from collections import Counter


def summarize_exercises(exercises):
    """Return a summary of all exercises: total count,
    distribution by layout, and the most recent attempts.

    Args:
        exercises: iterable of exercise-like objects exposing
            ``name``, ``layout``, ``length``, ``difficulty`` and
            ``attempts`` (iterable of attempt-like objects with a
            ``ts`` timestamp and a ``correct`` boolean).

    Returns:
        dict with keys ``total``, ``by_layout`` and ``recent``.
    """
    total = 0
    by_layout = Counter()
    recent = []

    for ex in exercises:
        total += 1
        by_layout[ex.layout] += 1
        for attempt in getattr(ex, "attempts", ()) or ():
            recent.append((attempt.ts, attempt.correct, ex.name))

    recent.sort(key=lambda item: item[0], reverse=True)
    recent = [attempt for _, _, attempt in recent]

    return {
        "total": total,
        "by_layout": dict(by_layout),
        "recent": recent[:10],
    }


def format_exercise_summary(summary):
    """Render the exercise summary as a human-readable block of text."""
    lines = []

    lines.append("Exercise summary")
    lines.append("= " * 20)
    lines.append(f"Total exercises: {summary['total']}")

    lines.append("Distribution by layout:")
    for layout, count in sorted(summary["by_layout"].items()):
        lines.append(f"  {layout}: {count}")

    lines.append("")
    lines.append("Most recent attempts:")
    if not summary["recent"]:
        lines.append("  (none)")
    for ts, correct, name in summary["recent"]:
        status = "ok" if correct else "err"
        lines.append(f"  {ts}  {status}  {name}")

    return "\n".join(lines)
