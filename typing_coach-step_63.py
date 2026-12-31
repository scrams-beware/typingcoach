# === Stage 63: Обработка ошибок верхнего уровня ===
# Project: TypingCoach
import sys


class TypingCoachError(Exception):
    """Base error for TypingCoach, carries an exit code."""

    def __init__(self, message, code=1):
        super().__init__(message)
        self.message = message
        self.code = code


class InvalidExerciseError(TypingCoachError):
    """Raised when an exercise definition is malformed."""

    def __init__(self, message, code=2):
        super().__init__(message, code)


class InputMismatchError(TypingCoachError):
    """Raised when user input does not match the expected text."""

    def __init__(self, message, code=3):
        super().__init__(message, code)


class KeyboardInterruptError(TypingCoachError):
    """Raised when the user aborts the program with Ctrl-C."""

    def __init__(self, message="Operation cancelled by user.", code=130):
        super().__init__(message, code)


def format_failure(error):
    """Build a human-readable message prefixed with the error code."""
    return "[{code}] {message}".format(code=error.code, message=error.message)


def run_with_handling(func, *args):
    """Execute func(*args) and turn any raised error into a clean message."""
    try:
        return func(*args)
    except KeyboardInterruptError as exc:
        print(format_failure(exc))
        return exc.code
    except TypingCoachError as exc:
        print(format_failure(exc))
        return exc.code
    except ValueError as exc:
        print("[1] {0}: {1}".format(type(exc).__name__, exc))
        return 1
    except OSError as exc:
        print("[1] I/O error: {0}".format(exc))
        return 1
    except Exception as exc:  # noqa: BLE001
        print("[1] Unexpected error: {0}: {1}".format(type(exc).__name__, exc))
        return 1


def main(argv):
    """Entry point: parse arguments, then delegate to the exercise runner."""
    if len(argv) < 2:
        raise InvalidExerciseError(
            "No exercise name provided.",
            code=2,
        )
    exercise_id = argv[1]
    try:
        return run_with_handling(
            main_inner, exercise_id
        )
    except KeyboardInterrupt:
        raise KeyboardInterruptError()


def main_inner(exercise_id):
    """Locate an exercise and start a typing attempt."""
    exercise = load_exercise(exercise_id)
    attempt = run_attempt(exercise)
    report_attempt(attempt)
    return 0


def load_exercise(exercise_id):
    """Return an exercise object for the given identifier."""
    if not exercise_id:
        raise InvalidExerciseError("Exercise identifier is empty.", code=2)
    return Exercise(exercise_id, "default", "en", 100, "easy")


def run_attempt(exercise):
    """Collect user input and record a single attempt."""
    return Attempt(exercise.name, input())


def report_attempt(attempt):
    """Print a summary line for the completed attempt."""
    print("Attempt: {0} (text: {1})".format(attempt.name, attempt.text))


class Exercise:
    """An exercise: title, layout, length and difficulty."""

    def __init__(self, name, layout, length, difficulty):
        self.name = name
        self.layout = layout
        self.length = length
        self.difficulty = difficulty

    def __repr__(self):
        return "Exercise({0!r}, {1!r}, {2!r}, {3!r})".format(
            self.name, self.layout, self.length, self.difficulty
        )


class Attempt:
    """A single typing attempt tied to an exercise."""

    def __init__(self, exercise_name, text):
        self.exercise_name = exercise_name
        self.text = text

    def __repr__(self):
        return "Attempt({0!r}, {1!r})".format(self.exercise_name, self.text)


if __name__ == "__main__":
    sys.exit(main(sys.argv))
