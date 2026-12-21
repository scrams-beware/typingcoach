# === Stage 47: Режим dry-run ===
# Project: TypingCoach
def describe_change(old_value, new_value, label):
    if old_value == new_value:
        return f"{label} stays the same: {old_value!r}"
    if isinstance(old_value, list) and isinstance(new_value, list):
        added = list(new_value[len(old_value):])
        removed = list(old_value[len(new_value):])
        parts = []
        if added:
            parts.append(f"added {added!r}")
        if removed:
            parts.append(f"removed {removed!r}")
        return f"{label} would {'; '.join(parts)}"
    return f"{label} would change from {old_value!r} to {new_value!r}"


def preview_exercise_update(exercise, changes, label="exercise"):
    updates = []
    for field, new_value in changes.items():
        old_value = getattr(exercise, field)
        if field == "length":
            new_value = int(new_value)
        description = describe_change(old_value, new_value, f"{label}.{field}")
        updates.append(description)
    return updates


def preview_attempt_reset(attempt, label="attempt"):
    changes = {
        "success": False,
        "errors": 0,
        "wpm": 0.0,
        "accuracy": 100.0,
    }
    return preview_exercise_update(attempt, changes, label)


def preview_progress_clear(progress, label="progress"):
    return preview_exercise_update(progress, label=label)


def preview_list_delete(items, index, label="item"):
    if not (0 <= index < len(items)):
        raise IndexError(f"{label} index {index} out of range")
    removed = items[index]
    return [f"{label} at {index} would be removed: {removed!r}"]


def print_dry_run(updates):
    if not updates:
        print("No changes would be made.")
        return
    print("Dry run: the following changes would be applied:")
    for update in updates:
        print(f"  - {update}")
