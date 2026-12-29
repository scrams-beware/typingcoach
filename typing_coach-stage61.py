# === Stage 61: Индексы по полям ===
# Project: TypingCoach
import hashlib


def build_indexes(exercises):
    """Build secondary indexes over the exercise fields and return them."""
    title_index = {}
    layout_index = {}

    for exercise in exercises:
        title = exercise["name"]
        layout = exercise["layout"]

        title_index.setdefault(title.lower(), []).append(exercise)
        layout_index.setdefault(layout.lower(), []).append(exercise)

    return title_index, layout_index


def lookup_by_title(title_index, query):
    """Return exercises whose title matches the query, case-insensitively."""
    key = query.strip().lower()
    return list(title_index.get(key, []))


def lookup_by_layout(layout_index, query):
    """Return exercises whose layout matches the query, case-insensitively."""
    key = query.strip().lower()
    return list(layout_index.get(key, []))


def lookup_by_title_prefix(title_index, prefix):
    """Return exercises whose title starts with the given prefix."""
    matches = []
    for title, exercises in title_index.items():
        if title.startswith(prefix.lower()):
            matches.extend(exercises)
    return matches


def lookup_by_layout_prefix(layout_index, prefix):
    """Return exercises whose layout starts with the given prefix."""
    matches = []
    for layout, exercises in layout_index.items():
        if layout.startswith(prefix.lower()):
            matches.extend(exercises)
    return matches


def hash_index_key(layout_index, exercise_id):
    """Return a stable hash for an exercise so it can be cached in a set."""
    digest = hashlib.sha1(exercise_id.encode("utf-8")).hexdigest()
    return digest


def index_layouts(exercises):
    """Return a set of distinct layout keys present in the exercises."""
    return {exercise["layout"].lower() for exercise in exercises}


def index_titles(exercises):
    """Return a set of distinct title keys present in the exercises."""
    return {exercise["name"].lower() for exercise in exercises}


def find_by_id(exercises, exercise_id):
    """Return the exercise with the given id, or None if not found."""
    for exercise in exercises:
        if exercise["id"] == exercise_id:
            return exercise
    return None


def build_search_indexes(exercises):
    """Build all secondary indexes for a collection of exercises at once."""
    title_index = build_indexes(exercises)
    return {
        "by_title": title_index[0],
        "by_layout": title_index[1],
        "layouts": index_layouts(exercises),
        "titles": index_titles(exercises),
    }
