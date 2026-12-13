# === Stage 38: HTML-отчёт ===
# Project: TypingCoach
from html import escape


def build_report(exercise, attempts):
    title = escape(exercise["name"])
    layout = escape(exercise["layout"])
    length = exercise["length"]
    difficulty = escape(exercise["difficulty"])

    lines = [
        "<!DOCTYPE html>",
        "<html lang=\"en\">",
        "<head>",
        f"<meta charset=\"utf-8\">",
        f"<title>TypingCoach Report - {title}</title>",
        "</head>",
        "<body>",
        f"<h1>{title}</h1>",
        f"<p>Layout: {layout}</p>",
        f"<p>Length: {length} characters</p>",
        f"<p>Difficulty: {difficulty}</p>",
        "<h2>Attempts</h2>",
    ]

    if not attempts:
        lines.append("<p>No attempts recorded yet.</p>")
    else:
        for attempt in attempts:
            attempt_id = escape(attempt["id"])
            words_per_minute = attempt["words_per_minute"]
            accuracy = attempt["accuracy"]
            errors = attempt["errors"]
            lines.append(
                f"<p>Attempt {attempt_id}: "
                f"{words_per_minute} wpm, "
                f"{accuracy}% accuracy, {errors} errors</p>"
            )

    lines.extend(["</body>", "</html>"])
    return "\n".join(lines)
