# === Stage 62: Генератор демо-данных ===
# Project: TypingCoach
import random
import string
from typing import List, Dict

SEED = 42
NUM_EXERCISES = 500
BASE_WORDS = [
    "the", "be", "to", "of", "and", "a", "in", "that", "have", "it",
    "for", "not", "on", "with", "he", "as", "you", "do", "at", "this",
    "but", "his", "by", "from", "they", "we", "say", "her", "she", "or",
    "one", "all", "will", "there", "see", "each", "which", "go", "come", "can",
]

DIFFICULTY_WORDS = {
    "easy": ["walk", "jump", "read", "play", "time", "light", "water", "stone", "green", "black"],
    "medium": ["keyboard", "practice", "focus", "rhythm", "accuracy", "speed", "language", "exercise", "session", "progress"],
    "hard": ["governance", "serendipity", "eloquent", "quintessential", "philosophical", "archaeological", "uncompromising", "indispensable", "meticulous", "unprecedented"],
}

LAYOUTS = ["qwerty", "dvorak", "colemak"]


def _word_for_difficulty(difficulty: str) -> str:
    words = DIFFICULTY_WORDS.get(difficulty, DIFFICULTY_WORDS["medium"])
    return random.choice(words)


def _random_word(min_len: int, max_len: int, difficulty: str) -> str:
    length = random.randint(min_len, max_len)
    chars = string.ascii_lowercase
    return "".join(random.choice(chars) for _ in range(length))


def generate_exercise(index: int, length: int, difficulty: str, layout: str) -> Dict:
    words = []
    while len(" ".join(words)) < length:
        word = _random_word(3, 7, difficulty)
        words.append(word)
    text = " ".join(words)
    if len(text) > length:
        text = text[:length].rstrip()
    return {
        "id": index,
        "title": f"{difficulty.capitalize()} typing drill {index:04d}",
        "layout": layout,
        "length": length,
        "difficulty": difficulty,
        "text": text,
    }


def build_dataset(seed: int = SEED, num_exercises: int = NUM_EXERCISES) -> List[Dict]:
    random.seed(seed)
    exercises = []
    for i in range(num_exercises):
        difficulty = random.choice(["easy", "medium", "hard"])
        length = random.choice([100, 200, 300, 500, 1000])
        layout = random.choice(LAYOUTS)
        exercises.append(generate_exercise(i, length, difficulty, layout))
    return exercises


def generate_exercises_with_seed(seed: int = SEED, count: int = NUM_EXERCISES) -> List[Dict]:
    return build_dataset(seed, count)


if __name__ == "__main__":
    sample = generate_exercises_with_seed(42, 10)
    print(f"Generated {len(sample)} exercises with seed 42")
    for exercise in sample[:3]:
        print(f"ID {exercise['id']}: {exercise['title']} [{exercise['difficulty']}, {exercise['layout']}, {exercise['length']} chars]")
        print(f"  Text: {exercise['text'][:60]}...")
