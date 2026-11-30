# === Stage 16: История изменений ===
# Project: TypingCoach
from datetime import datetime


class Change:
    def __init__(self, field, value, previous_value=None):
        self.field = field
        self.value = value
        self.previous_value = previous_value
        self.timestamp = datetime.now()

    def description(self):
        if self.previous_value is None:
            return f"{self.field} set to {self.value}"
        return f"{self.field} changed from {self.previous_value} to {self.value}"


class ExerciseHistory:
    def __init__(self):
        self.changes = []

    def add_change(self, exercise, field, value, previous_value=None):
        self.changes.append(
            Change(field, value, previous_value, datetime.now())
        )

    def latest_changes(self, limit=10):
        return list(self.changes)[-limit:]

    def format_history(self, exercise_name):
        lines = [f"History for '{exercise_name}':"]
        for change in reversed(self.changes):
            lines.append(f"  {change.timestamp.strftime('%Y-%m-%d %H:%M:%S')} - {change.description()}")
        return "\n".join(lines)

    def clear(self):
        self.changes = []
