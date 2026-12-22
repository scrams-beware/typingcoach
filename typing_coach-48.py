# === Stage 48: Подсказки команд ===
# Project: TypingCoach
import difflib


def suggest_correction(query, candidates, cutoff=0.6):
    if not query:
        return []
    if not candidates:
        return []
    matcher = difflib.SequenceMatcher(None, query, "")
    ratio = matcher.ratio()
    if ratio >= cutoff:
        return [query]
    suggestions = []
    for candidate in candidates:
        if candidate == query:
            continue
        sequence = difflib.SequenceMatcher(None, candidate, "")
        ratio = sequence.ratio()
        if ratio >= cutoff:
            suggestions.append(candidate)
    suggestions.sort(key=lambda item: item.lower())
    return suggestions
