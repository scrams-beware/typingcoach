# === Stage 27: Ключевые метрики ===
# Project: TypingCoach
from collections import Counter


def compute_metrics(exercise, attempts):
    """Return key metrics for an exercise based on its attempts.

    exercise: dict with 'length' (total characters)
    attempts: list of attempt dicts, each with:
        'correct_chars', 'total_chars', 'errors'
    """
    total_chars = sum(a['total_chars'] for a in attempts)
    total_errors = sum(a['errors'] for a in attempts)
    correct_chars = sum(a['correct_chars'] for a in attempts)

    if total_chars > 0:
        accuracy = correct_chars / total_chars * 100.0
    else:
        accuracy = 100.0

    total_time = sum(a.get('time_seconds', 0) for a in attempts)
    if total_time > 0:
        wpm = correct_chars / total_time / 5.0
        cps = correct_chars / total_time
    else:
        wpm = 0.0
        cps = 0.0

    return {
        'attempts': len(attempts),
        'total_chars': total_chars,
        'correct_chars': correct_chars,
        'errors': total_errors,
        'accuracy': round(accuracy, 1),
        'wpm': round(wpm, 1),
        'cps': round(cps, 1),
    }


def format_report(metrics, exercise):
    """Build a readable progress report string from metrics."""
    name = exercise.get('name', 'exercise')
    layout = exercise.get('layout', 'en')
    length = exercise.get('length', 0)
    difficulty = exercise.get('difficulty', 'n/a')

    lines = [
        f"Exercise: {name}",
        f"Layout: {layout} | Length: {length} chars | Difficulty: {difficulty}",
        f"Attempts: {metrics['attempts']}",
        f"Total characters: {metrics['total_chars']}",
        f"Correct characters: {metrics['correct_chars']}",
        f"Errors: {metrics['errors']}",
        f"Accuracy: {metrics['accuracy']}%",
        f"WPM: {metrics['wpm']}",
        f"CPS: {metrics['cps']}",
    ]
    return "\n".join(lines)


def print_progress(metrics, exercise):
    """Print a nicely formatted progress report to the console."""
    report = format_report(metrics, exercise)
    bar = "=" * len(report)
    print(bar)
    print(report)
    print(bar)
