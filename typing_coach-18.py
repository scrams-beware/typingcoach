# === Stage 18: Недельный отчёт ===
# Project: TypingCoach
def weekly_report(exercise_id, attempts):
    """Build a weekly text report for one exercise from its attempts."""
    header = "WEEKLY REPORT".center(70)
    sep = "=" * 70
    line = "-" * 70
    rows = []
    date_format = "%Y-%m-%d"

    days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
    week_days = {}
    for day_name in days:
        week_days[day_name] = {}

    for attempt in attempts:
        if attempt["date"] < "2025-01-06" or attempt["date"] > "2025-01-12":
            continue
        day = _day_for_date(attempt["date"])
        week_days[day].setdefault(
            attempt["exercise_id"],
            {
                "count": 0,
                "total_wpm": 0,
                "total_errors": 0,
                "total_time": 0,
            },
        )
        stat = week_days[day][attempt["exercise_id"]]
        stat["count"] += 1
        stat["total_wpm"] += attempt["wpm"]
        stat["total_errors"] += attempt["errors"]
        stat["total_time"] += attempt["time"]

    title = f"{header}\n{sep}\n"
    title += f"Exercise: {exercise_id}\n{line}\n"
    title += f"{'Day':<6}{'Attempts':>10}{'Avg WPM':>10}{'Errors':>8}{'Total Time':>12}\n"
    title += f"{sep}\n"

    for day in days:
        stat = week_days.get(day, {})
        attempts_count = stat.get("count", 0)
        if attempts_count == 0:
            rows.append(
                f"{day:<6}{'-':>10}{'-':>10}{'-':>8}{'-':>12}"
            )
            continue
        avg_wpm = stat["total_wpm"] / attempts_count
        total_errors = stat["total_errors"]
        total_time = stat["total_time"]
        rows.append(
            f"{day:<6}{attempts_count:>10}{avg_wpm:>10.1f}"
            f"{total_errors:>8}{total_time:>12}"
        )

    total_attempts = sum(stat.get("count", 0) for stat in week_days.values())
    grand_errors = sum(stat.get("total_errors", 0) for stat in week_days.values())
    grand_time = sum(stat.get("total_time", 0) for stat in week_days.values())
    footer = (
        f"\n{line}\n"
        f"Total attempts: {total_attempts}\n"
        f"Total errors: {grand_errors}\n"
        f"Total time: {grand_time} min\n"
        f"{sep}\n"
    )

    return title + "\n".join(rows) + footer


def _day_for_date(date_str):
    from datetime import datetime

    date = datetime.strptime(date_str, "%Y-%m-%d")
    return days[date.weekday()]
