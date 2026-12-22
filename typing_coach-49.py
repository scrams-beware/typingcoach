# === Stage 49: Справка по командам ===
# Project: TypingCoach
HELP_ENTRIES = [
    ("start", "Start a typing exercise", "start --text 'Hello world'"),
    ("stop", "Stop the current exercise", "stop"),
    ("speed", "Show current WPM", "speed"),
    ("errors", "Show error count", "errors"),
    ("progress", "Show progress percentage", "progress 50"),
    ("reset", "Reset all progress", "reset"),
    ("help", "Show this help", "help"),
]


def get_help(command):
    for name, description, example in HELP_ENTRIES:
        if name == command:
            return f"{name}: {description}\nExample: {example}"
    return f"Unknown command: {command}"


def format_help():
    lines = ["TypingCoach commands:", ""]
    for name, description, example in HELP_ENTRIES:
        lines.append(f"{name:<10} {description}")
        lines.append(f"             {example}")
    lines.append("")
    lines.append("Type 'help' to see this message.")
    return "\n".join(lines)
