# === Stage 22: Серии по дням ===
# Project: TypingCoach
from collections import Counter


def group_consecutive_days(actions):
    """Return a list of consecutive-day groups for given actions.

    An action is a mapping with at least ``date`` and ``exercise_id`` keys.
    Actions are grouped by ``exercise_id``. Within each exercise the actions
    are sorted by date and maximal runs of calendar days with no gap are
    collected. Each group is a list of the original action mappings, ordered
    from the earliest to the latest date.
    """
    groups = []

    def sort_key(action):
        return (action.get("exercise_id"), action.get("date"))

    ordered = sorted(actions, key=sort_key)

    current_group = []
    current_exercise = None
    previous_date = None

    for action in ordered:
        exercise_id = action.get("exercise_id")
        date = _to_date(action.get("date"))

        if exercise_id != current_exercise:
            if current_group:
                groups.append(current_group)
            current_group = [action]
            current_exercise = exercise_id
            previous_date = date
            continue

        if previous_date is None:
            current_group.append(action)
            previous_date = date
            continue

        if _date_delta(previous_date, date) == 1:
            current_group.append(action)
            previous_date = date
        else:
            if current_group:
                groups.append(current_group)
            current_group = [action]
            previous_date = date

    if current_group:
        groups.append(current_group)

    return groups


def _to_date(value):
    """Convert a date value to a ``datetime.date`` or return ``None``."""
    if value is None:
        return None

    if isinstance(value, (tuple, list)) and len(value) == 3:
        try:
            return date(value[0], value[1], value[2])
        except ValueError:
            return None

    if isinstance(value, str):
        try:
            return datetime.strptime(value, "%Y-%m-%d").date()
        except ValueError:
            return None

    if isinstance(value, datetime.date):
        return value

    return None


def _date_delta(first, second):
    """Return the number of days between two ``datetime.date`` values."""
    if first is None or second is None:
        return None
    return (second - first).days
