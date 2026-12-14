# === Stage 39: Табличный вывод ===
# Project: TypingCoach
def truncate(value, width):
    text = str(value)
    if len(text) <= width:
        return text
    if width <= 1:
        return ""
    return text[: width - 1].rstrip() + "…"


def format_row(row, widths):
    cells = []
    for value, width in zip(row, widths):
        cells.append(truncate(value, width).ljust(width))
    return "  ".join(cells)


def render_table(headers, rows):
    table = [headers] + list(rows)
    widths = []
    for index, column in enumerate(zip(*table)):
        widths.append(max(len(item) for item in column))
    lines = [format_row(table[0], widths), "  ".join("-" * w for w in widths)]
    lines.extend(format_row(row, widths) for row in table[1:])
    return "\n".join(lines)


def format_attempt(attempt, widths):
    return render_table(
        ["name", "layout", "length", "difficulty"],
        [[attempt["title"], attempt["layout"], attempt["length"], attempt["difficulty"]]],
        widths,
    )


def format_progress(progress, widths):
    return render_table(
        ["total", "best", "avg", "errors"],
        [[progress["total"], progress["best"], progress["average"], progress["errors"]]],
        widths,
    )
