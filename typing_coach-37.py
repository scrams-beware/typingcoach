# === Stage 37: Отчёт в Markdown ===
# Project: TypingCoach
import datetime


def render_markdown_report(exercise, attempts, generated_at=None):
    if generated_at is None:
        generated_at = datetime.datetime.now()
    lines = []
    lines.append(f"# TypingCoach Report")
    lines.append("")
    lines.append(f"Generated: {generated_at.strftime('%Y-%m-%d %H:%M:%S')}")
    lines.append("")
    lines.append(f"Exercise: {exercise['title']} ({exercise['layout']}, "
                 f"length {exercise['length']}, difficulty {exercise['difficulty']})")
    lines.append("")
    lines.append("| Attempt | WPM | Accuracy | Errors | Keystrokes | Time (s) | Duration (s) |")
    lines.append("| --- | ---: | ---: | ---: | ---: | ---: | ---: |")
    for attempt in attempts:
        lines.append(f"| {attempt['attempt_id']} | {attempt['wpm']} | "
                     f"{attempt['accuracy']} | {attempt['errors']} | "
                     f"{attempt['keystrokes']} | {attempt['time_spent']} | "
                     f"{attempt['duration']} |")
    return "\n".join(lines)


def export_to_markdown(exercise, attempts, path):
    report = render_markdown_report(exercise, attempts)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(report)
    return path


def parse_markdown_table(text):
    rows = []
    for line in text.splitlines():
        line = line.strip()
        if not line or line.startswith("#") or line.startswith("|"):
            continue
        if ":" not in line:
            continue
        cells = [cell.strip() for cell in line.split("|") if cell.strip()]
        rows.append(cells)
    return rows


def summarize_markdown(rows):
    if not rows:
        return []
    summary = []
    for row in rows:
        if len(row) < 7:
            continue
        try:
            wpm = float(row[1])
            accuracy = float(row[2])
            errors = int(row[3])
            keystrokes = int(row[4])
            time_spent = float(row[5])
            duration = float(row[6])
        except (ValueError, IndexError):
            continue
        summary.append({
            "attempt_id": row[0],
            "wpm": wpm,
            "accuracy": accuracy,
            "errors": errors,
            "keystrokes": keystrokes,
            "time_spent": time_spent,
            "duration": duration,
        })
    return summary
