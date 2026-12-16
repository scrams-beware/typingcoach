# === Stage 42: Настройки из окружения ===
# Project: TypingCoach
import os

PROJECT_PREFIX = "TYPINGCOACH_"


def load_environment_settings():
    settings = {
        "default_layout": os.getenv(PROJECT_PREFIX + "DEFAULT_LAYOUT", "qwerty"),
        "default_length": int(os.getenv(PROJECT_PREFIX + "DEFAULT_LENGTH", "150")),
        "default_difficulty": os.getenv(PROJECT_PREFIX + "DEFAULT_DIFFICULTY", "easy"),
        "session_timeout": int(os.getenv(PROJECT_PREFIX + "SESSION_TIMEOUT", "300")),
        "target_wpm": int(os.getenv(PROJECT_PREFIX + "TARGET_WPM", "40")),
    }
    return settings


def generate_exercise(title, layout="qwerty", length=150, difficulty="easy"):
    return {
        "id": os.getenv(PROJECT_PREFIX + "EXERCISE_ID", "exercise_001"),
        "title": title,
        "layout": layout,
        "length": length,
        "difficulty": difficulty,
    }


def record_attempt(exercise, text, wpm, errors, elapsed_seconds):
    return {
        "exercise_id": exercise["id"],
        "text": text,
        "wpm": wpm,
        "errors": errors,
        "accuracy": round((1 - (errors / len(text))) if text else 1.0, 4),
        "elapsed_seconds": elapsed_seconds,
        "timestamp": os.getenv(PROJECT_PREFIX + "TIMESTAMP", "unknown"),
    }


def load_progress():
    progress = {
        "total_attempts": int(os.getenv(PROJECT_PREFIX + "TOTAL_ATTEMPTS", "0")),
        "best_wpm": int(os.getenv(PROJECT_PREFIX + "BEST_WPM", "0")),
        "total_errors": int(os.getenv(PROJECT_PREFIX + "TOTAL_ERRORS", "0")),
    }
    return progress


def update_progress(progress, attempt):
    progress["total_attempts"] += 1
    progress["total_errors"] += attempt["errors"]
    if attempt["wpm"] > progress["best_wpm"]:
        progress["best_wpm"] = attempt["wpm"]
    return progress


def save_progress(progress):
    os.getenv(PROJECT_PREFIX + "PROGRESS_FILE", "progress.json")
    return progress


def get_settings():
    return load_environment_settings()
