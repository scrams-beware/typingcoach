# === Stage 25: Прогноз сроков ===
# Project: TypingCoach
import datetime


class Exercise:
    def __init__(self, name, layout, length, difficulty):
        self.name = name
        self.layout = layout
        self.length = length
        self.difficulty = difficulty

    def exercise_id(self):
        return self.name + "_" + self.layout + "_" + str(self.length) + "_" + self.difficulty


class Attempt:
    def __init__(self, exercise, started_at, finished_at, wpm):
        self.exercise = exercise
        self.started_at = started_at
        self.finished_at = finished_at
        self.wpm = wpm

    def duration_seconds(self):
        return (self.finished_at - self.started_at).total_seconds()

    def wpm_estimated(self):
        seconds = self.duration_seconds()
        if seconds <= 0:
            return 0.0
        return round(self.wpm / (seconds / 60.0), 2)


class ProgressTracker:
    def __init__(self):
        self.attempts_by_exercise = {}

    def register_attempt(self, attempt):
        exercise = attempt.exercise
        exercise_id = exercise.exercise_id()
        if exercise_id not in self.attempts_by_exercise:
            self.attempts_by_exercise[exercise_id] = []
        self.attempts_by_exercise[exercise_id].append(attempt)

    def last_attempts(self, exercise, count):
        exercise_id = exercise.exercise_id()
        attempts = self.attempts_by_exercise.get(exercise_id, [])
        return list(reversed(attempts))[-count:]

    def forecast_next_wpm(self, exercise, count=3):
        recent = self.last_attempts(exercise, count)
        if not recent:
            return None
        values = [attempt.wpm_estimated() for attempt in recent]
        if not values:
            return None
        if len(values) == 1:
            return values[0]
        if len(values) == 2:
            return values[0] + (values[1] - values[0])
        step = values[-1] - values[-2]
        return round(values[-1] + step, 2)

    def forecast_next_date(self, exercise, reference_date, count=3):
        recent = self.last_attempts(exercise, count)
        if not recent:
            return None
        timestamps = [attempt.finished_at for attempt in recent]
        if not timestamps:
            return None
        if len(timestamps) == 1:
            return timestamps[0] + datetime.timedelta(days=1)
        intervals = []
        for i in range(1, len(timestamps)):
            delta = timestamps[i] - timestamps[i - 1]
            days = delta.days
            if days <= 0:
                days = 1
            intervals.append(days)
        if len(intervals) == 1:
            return timestamps[-1] + datetime.timedelta(days=intervals[0])
        if len(intervals) == 2:
            return timestamps[-1] + datetime.timedelta(days=intervals[0] + intervals[1])
        step = intervals[-1] - intervals[-2]
        if step <= 0:
            step = 1
        return timestamps[-1] + datetime.timedelta(days=intervals[-1] + step)
