# === Stage 54: Роли доступа ===
# Project: TypingCoach
from functools import wraps


def require(permission):
    def decorator(func):
        @wraps(func)
        def wrapper(self, *args, **kwargs):
            if not self.has_permission(permission):
                raise PermissionError(
                    f"{self.name} lacks the '{permission}' role"
                )
            return func(self, *args, **kwargs)
        return wrapper
    return decorator


class Reader:
    def __init__(self, name="reader"):
        self.name = name
        self.roles = {"read"}

    @property
    def permission(self):
        return "read"

    def has_permission(self, permission):
        return permission in self.roles

    def read(self, exercise):
        return exercise.to_public(exercise)


class Editor(Reader):
    def __init__(self, name="editor"):
        super().__init__(name)
        self.roles.add("edit")

    @property
    def permission(self):
        return "edit"

    def has_permission(self, permission):
        return "edit" in self.roles


def check_permission(user, required):
    return user.has_permission(required)


def read_or_edit(user, exercise):
    if check_permission(user, "edit"):
        return exercise.to_public(exercise)
    return exercise.to_public(Reader())


def save_progress(user, exercise, attempt):
    if not check_permission(user, "edit"):
        raise PermissionError(
            f"{user.name} is not allowed to save progress"
        )
    return exercise.append_attempt(attempt)


def load_progress(exercise):
    return exercise.attempts


def get_score(attempt):
    return attempt.wpm


def get_accuracy(attempt):
    return attempt.accuracy
