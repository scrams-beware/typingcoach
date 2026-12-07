# === Stage 29: Активность по дням недели ===
# Project: TypingCoach
from collections import OrderedDict


def build_weekly_activity_map(attempts):
    """Return a text map of typing activity by day of the week.

    The function inspects all attempts, groups them by the day they were
    made and produces a compact textual report ordered Monday to Sunday.
    Each entry shows the day name, the number of attempts and the total
    typed characters for that day.

    Parameters
    ----------
    attempts : list of dict
        Each attempt must contain the keys ``day`` (a string like
        ``"monday"``) and ``characters`` (an integer number of typed
        characters). Attempts without a ``day`` are ignored.

    Returns
    -------
    str
        A multi-line text report. The first line is a header, the second
        line explains the column order, and the remaining lines contain
        one record per day. If no valid attempts exist a single line with
        the word ``none`` is returned.
    """
    days_order = [
        "monday",
        "tuesday",
        "wednesday",
        "thursday",
        "friday",
        "saturday",
        "sunday",
    ]
    day_labels = {
        "monday": "Mon",
        "tuesday": "Tue",
        "wednesday": "Wed",
        "thursday": "Thu",
        "friday": "Fri",
        "saturday": "Sat",
        "sunday": "Sun",
    }

    stats = OrderedDict()
    for attempt in attempts:
        day = attempt.get("day")
        if day is None:
            continue
        day_key = day.lower()
        if day_key not in day_labels:
            continue
        if day_key not in stats:
            stats[day_key] = {"attempts": 0, "characters": 0}
        stats[day_key]["attempts"] += 1
        characters = attempt.get("characters", 0)
        stats[day_key]["characters"] += characters

    if not stats:
        return "none"

    lines = []
    lines.append("Weekly Activity Map")
    lines.append("Day | Attempts | Characters")
    lines.append("-" * 20)
    for day_key in days_order:
        if day_key in stats:
            data = stats[day_key]
            lines.append(
                "{label} | {attempts:<8} | {characters}".format(
                    label=day_labels[day_key],
                    attempts=data["attempts"],
                    characters=data["characters"],
                )
            )
    return "\n".join(lines)
