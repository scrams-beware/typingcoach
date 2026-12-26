# === Stage 55: Напоминания ===
# Project: TypingCoach
from datetime import date


class Reminder:
    def __init__(self, exercise_id, due_date):
        self.exercise_id = exercise_id
        self.due_date = due_date

    def is_overdue(self, today=None):
        if today is None:
            today = date.today()
        return self.due_date < today

    def __repr__(self):
        return f"Reminder(exercise_id={self.exercise_id}, due_date={self.due_date})"


def list_overdue_reminders(reminders, today=None):
    return [r for r in reminders if r.is_overdue(today)]
