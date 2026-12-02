# === Stage 19: Месячный отчёт ===
# Project: TypingCoach
from datetime import datetime

MONTHLY_REPORT = {
    "period": None,
    "previous_period": None,
    "total_sessions": 0,
    "total_practice_minutes": 0,
    "total_errors": 0,
    "total_characters": 0,
    "average_wpm": 0.0,
    "average_accuracy": 0.0,
    "total_sessions_prev": 0,
    "total_practice_minutes_prev": 0,
    "total_errors_prev": 0,
    "total_characters_prev": 0,
    "average_wpm_prev": 0.0,
    "average_accuracy_prev": 0.0,
    "sessions_delta": 0,
    "wpm_delta": 0.0,
    "accuracy_delta": 0.0,
    "error_rate": 0.0,
    "improvement": None,
}


def _to_month(value):
    if isinstance(value, datetime):
        return (value.year, value.month)
    if isinstance(value, str):
        try:
            return tuple(int(part) for part in value.split("-")[:2])
        except (ValueError, AttributeError):
            return (1, 1)
    return (1, 1)


def _month_key(timestamp):
    return _to_month(timestamp)


def _aggregate_attempts(timestamps, attempts):
    report = MONTHLY_REPORT.copy()
    report["period"] = month_key(timestamps[0]) if timestamps else None

    current = {
        "sessions": 0,
        "minutes": 0,
        "errors": 0,
        "characters": 0,
    }
    previous = {
        "sessions": 0,
        "minutes": 0,
        "errors": 0,
        "characters": 0,
    }

    for index, timestamp in enumerate(timestamps):
        month = month_key(timestamp)
        session = attempts[index] if index < len(attempts) else None
        if month != report["period"]:
            continue
        if session is None:
            continue
        current["sessions"] += 1
        current["minutes"] += session.get("duration_minutes", 0)
        current["errors"] += session.get("total_errors", 0)
        current["characters"] += session.get("total_characters", 0)

    for timestamp in timestamps:
        month = month_key(timestamp)
        if month == report["period"]:
            continue
        session = None
        for index, ts in enumerate(timestamps):
            if month_key(ts) == month and index < len(attempts):
                session = attempts[index]
                break
        if session is None:
            continue
        previous["sessions"] += 1
        previous["minutes"] += session.get("duration_minutes", 0)
        previous["errors"] += session.get("total_errors", 0)
        previous["characters"] += session.get("total_characters", 0)

    report["total_sessions"] = current["sessions"]
    report["total_practice_minutes"] = current["minutes"]
    report["total_errors"] = current["errors"]
    report["total_characters"] = current["characters"]
    report["average_wpm"] = (
        current["characters"] / 5 / current["minutes"]
        if current["minutes"] > 0 else 0.0
    )
    report["average_accuracy"] = (
        100.0 * (current["characters"] / (current["characters"] + current["errors"]))
        if current["characters"] + current["errors"] > 0 else 100.0
    )

    report["total_sessions_prev"] = previous["sessions"]
    report["total_practice_minutes_prev"] = previous["minutes"]
    report["total_errors_prev"] = previous["errors"]
    report["total_characters_prev"] = previous["characters"]
    report["average_wpm_prev"] = (
        previous["characters"] / 5 / previous["minutes"]
        if previous["minutes"] > 0 else 0.0
    )
    report["average_accuracy_prev"] = (
        100.0 * (previous["characters"] / (previous["characters"] + previous["errors"]))
        if previous["characters"] + previous["errors"] > 0 else 100.0
    )

    report["sessions_delta"] = current["sessions"] - previous["sessions"]
    report["wpm_delta"] = report["average_wpm"] - report["average_wpm_prev"]
    report["accuracy_delta"] = report["average_accuracy"] - report["average_accuracy_prev"]
    report["error_rate"] = (
        100.0 * (current["errors"] / current["characters"])
        if current["characters"] > 0 else 0.0
    )

    if report["average_wpm"] > report["average_wpm_prev"]:
        report["improvement"] = "positive"
    elif report["average_wpm"] < report["average_wpm_prev"]:
        report["improvement"] = "negative"
    else:
        report["improvement"] = "stable"

    return report


def build_monthly_report(timestamps, attempts):
    report = _aggregate_attempts(timestamps, attempts)
    if not timestamps:
        report["period"] = datetime.now()
    return report
