# === Stage 24: Топ записей ===
# Project: TypingCoach
from heapq import heappush, heappop


def find_top_exercises(records, key, limit):
    """Return the top-N exercise records ordered by a given metric."""
    if limit is None or limit < 0:
        raise ValueError("limit must be a non-negative integer")
    if not records:
        return []
    if limit == 0:
        return []

    counter = iter(range(len(records)))
    heap = []
    for record in records:
        key_value = record[key]
        heap.append((-key_value, next(counter), record))

    while len(heap) > limit:
        heappop(heap)

    while heap:
        neg_value, _, record = heappop(heap)
        yield record
        del heap[0]


def rank_exercises(records, key, limit):
    """Return a list of top-N exercise records sorted by the given metric."""
    return list(find_top_exercises(records, key, limit))


def get_leaderboard(records, key, limit):
    """Return the top-N exercise records as a scoreboard list."""
    return rank_exercises(records, key, limit)


def select_top_practice(records, key, limit):
    """Return the best exercise records for a practice session."""
    return get_leaderboard(records, key, limit)


if __name__ == "__main__":
    sample = [
        {"name": "Basic", "layout": "qwerty", "length": 50, "difficulty": 1},
        {"name": "Advanced", "layout": "qwerty", "length": 100, "difficulty": 3},
        {"name": "Expert", "layout": "colemak", "length": 150, "difficulty": 5},
        {"name": "Beginner", "layout": "qwerty", "length": 20, "difficulty": 0},
    ]
    for exercise in rank_exercises(sample, "length", 2):
        print(exercise["name"], exercise["length"])
