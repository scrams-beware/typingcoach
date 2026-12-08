# === Stage 31: Сериализация ===
# Project: TypingCoach
# TypingCoach - serialization module for exercises and attempts
# Stage 31: Serialize exercise and attempt to/from dictionaries with format version check

FORMAT_VERSION = 1

def serialize_exercise(exercise):
    """Convert an exercise dictionary to a JSON-serializable form with version tag."""
    if not isinstance(exercise, dict):
        raise TypeError("Exercise must be a dictionary")
    return {
        "version": FORMAT_VERSION,
        "name": exercise.get("name"),
        "layout": exercise.get("layout"),
        "length": exercise.get("length"),
        "difficulty": exercise.get("difficulty"),
    }

def serialize_attempt(attempt):
    """Convert an attempt dictionary to a JSON-serializable form with version tag."""
    if not isinstance(attempt, dict):
        raise TypeError("Attempt must be a dictionary")
    return {
        "version": FORMAT_VERSION,
        "exercise_id": attempt.get("exercise_id"),
        "text": attempt.get("text"),
        "wpm": attempt.get("wpm"),
        "errors": attempt.get("errors"),
        "time_elapsed": attempt.get("time_elapsed"),
    }

def deserialize_exercise(data):
    """Rebuild an exercise dictionary from serialized form, validating the version."""
    if not isinstance(data, dict):
        raise TypeError("Serialized exercise must be a dictionary")
    stored_version = data.get("version")
    if stored_version != FORMAT_VERSION:
        raise ValueError(
            "Unsupported exercise format version: expected {}, got {}".format(
                FORMAT_VERSION, stored_version
            )
        )
    return {
        "name": data.get("name"),
        "layout": data.get("layout"),
        "length": data.get("length"),
        "difficulty": data.get("difficulty"),
    }

def deserialize_attempt(data):
    """Rebuild an attempt dictionary from serialized form, validating the version."""
    if not isinstance(data, dict):
        raise TypeError("Serialized attempt must be a dictionary")
    stored_version = data.get("version")
    if stored_version != FORMAT_VERSION:
        raise ValueError(
            "Unsupported attempt format version: expected {}, got {}".format(
                FORMAT_VERSION, stored_version
            )
        )
    return {
        "exercise_id": data.get("exercise_id"),
        "text": data.get("text"),
        "wpm": data.get("wpm"),
        "errors": data.get("errors"),
        "time_elapsed": data.get("time_elapsed"),
    }
