# === Stage 51: Пошаговый ввод ===
# Project: TypingCoach
from datetime import datetime


class StepError(Exception):
    """Raised when a step fails validation."""


def prompt_title():
    return input("Exercise title: ").strip()


def prompt_layout(title):
    layout = input(f"Layout for '{title}' (qwerty/asdf/colemak): ").strip().lower()
    if layout not in ("qwerty", "asdf", "colemak"):
        raise StepError("layout")
    return layout


def prompt_length(title):
    raw = input(f"Length for '{title}' (5-50 words): ").strip()
    if not raw.isdigit():
        raise StepError("length")
    length = int(raw)
    if not 5 <= length <= 50:
        raise StepError("length")
    return length


def prompt_difficulty(title):
    raw = input(f"Difficulty for '{title}' (easy/medium/hard): ").strip().lower()
    if raw not in ("easy", "medium", "hard"):
        raise StepError("difficulty")
    return raw


def prompt_content(title, length):
    words = []
    while len(words) < length:
        line = input(f"Content for '{title}' (enter {length} words): ").strip()
        if not line:
            raise StepError("content")
        words.extend(line.split())
    return " ".join(words[:length])


def build_step(title, layout, length, difficulty, content):
    return {
        "title": title,
        "layout": layout,
        "length": length,
        "difficulty": difficulty,
        "content": content,
        "created_at": datetime.now().isoformat(timespec="seconds"),
    }


def step_new_exercise():
    title = prompt_title()
    while not title:
        print("Title cannot be empty.")
        title = prompt_title()

    layout = prompt_layout(title)
    length = prompt_length(title)
    difficulty = prompt_difficulty(title)
    content = prompt_content(title, length)

    exercise = build_step(title, layout, length, difficulty, content)
    print(f"Exercise '{title}' created: {length} words, {difficulty}, layout {layout}")
    return exercise


def main():
    try:
        step_new_exercise()
    except StepError as exc:
        print(f"Error: invalid {exc}")


if __name__ == "__main__":
    main()
