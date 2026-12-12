# === Stage 36: Восстановление из копии ===
# Project: TypingCoach
import copy
import json
import logging
from pathlib import Path

logger = logging.getLogger("typingcoach.backup")

BACKUP_VERSION = 1
STRUCTURE = {
    "exercises": {"type": "list", "items": {
        "title": "str", "layout": "str", "length": "int", "difficulty": "str"}},
    "attempts": {"type": "list", "items": {
        "exercise_id": "int", "text": "str", "wpm": "float",
        "accuracy": "float", "errors": "int"}}
}


def _validate_scalar(value, expected_type):
    if expected_type == "int":
        return isinstance(value, int) and not isinstance(value, bool)
    return isinstance(value, expected_type)


def _validate_record(record, spec):
    if not isinstance(record, dict):
        return False
    for key, expected in spec.items():
        if key not in record:
            return False
        if not _validate_scalar(record[key], expected["type"]):
            return False
        if expected["type"] == "list":
            if not isinstance(record[key], list):
                return False
            if not all(_validate_record(item, expected["items"]) for item in record[key]):
                return False
    return True


def _validate_structure(data):
    if not isinstance(data, dict):
        return False
    return all(
        _validate_scalar(data.get(key), spec["type"])
        for key, spec in STRUCTURE.items()
    )


def load_backup(path, validate=True):
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    if validate and not _validate_structure(data):
        raise ValueError(f"Backup at {path} failed structure validation")
    return copy.deepcopy(data)


def save_backup(data, path):
    Path(path).write_text(
        json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    logger.info("Backup saved to %s", path)


def restore_backup(path, validate=True):
    data = load_backup(path, validate=validate)
    logger.info("Backup restored from %s", path)
    return data
