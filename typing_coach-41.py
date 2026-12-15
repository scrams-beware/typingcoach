# === Stage 41: Цветной вывод ===
# Project: TypingCoach
import os
import sys


def _detect_terminal_support():
    if os.environ.get("NO_COLOR") is not None:
        return False
    if os.environ.get("TERM") == "dumb":
        return False
    if not sys.stdout.isatty():
        return False
    return True


SUPPORTED = _detect_terminal_support()


def color_enabled():
    return SUPPORTED


def ansi(code, text):
    if not SUPPORTED:
        return text
    return f"\033[{code}m{text}\033[0m"


RESET = ansi("0", "")
BOLD = ansi("1", "")
DIM = ansi("2", "")
BLACK = ansi("30", "")
RED = ansi("31", "")
GREEN = ansi("32", "")
YELLOW = ansi("33", "")
BLUE = ansi("34", "")
MAGENTA = ansi("35", "")
CYAN = ansi("36", "")
WHITE = ansi("37", "")

EXERCISE = CYAN
EXERCISE_LABEL = "EXERCISE: "
EXERCISE_NAME = BOLD + WHITE
EXERCISE_LAYOUT = GREEN
EXERCISE_LENGTH = GREEN
EXERCISE_DIFFICULTY = YELLOW

ATTEMPT_LABEL = DIM
ATTEMPT_NAME = BOLD + WHITE
ATTEMPT_TEXT = WHITE
ATTEMPT_PROGRESS = CYAN

WPM = GREEN
ACCURACY = MAGENTA
ERRORS = RED
CORRECT = GREEN
MISS = RED
CORRECT_CHAR = GREEN
MISS_CHAR = RED
HINT_CHAR = DIM + WHITE
TIMING = YELLOW
TIMING_GOOD = GREEN
TIMING_BAD = RED
SUMMARY = BOLD + YELLOW
SUMMARY_RESET = RESET + BOLD + WHITE
