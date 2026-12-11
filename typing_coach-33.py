# === Stage 33: Импорт из CSV ===
# Project: TypingCoach
from csv import DictReader, excel_sticky, reader


def parse_csv_to_exercises(text):
    """Parse exercises from a CSV string.

    Map headers to fields and skip blank lines.

    Args:
        text: Raw CSV content as a string.

    Returns:
        List of dicts with keys: title, layout, length, difficulty.
    """
    reader_obj = DictReader(
        reader(text.splitlines(), delimiter=","),
        restkey=None,
        restval="",
    )
    exercises = []
    for row in reader_obj:
        if not row or all((value is None or value.strip() == "") for value in row.values()):
            continue
        exercises.append(
            {
                "title": row.get("title", "").strip(),
                "layout": row.get("layout", "").strip(),
                "length": int(row.get("length", "0").strip() or "0"),
                "difficulty": row.get("difficulty", "").strip(),
            }
        )
    return exercises
