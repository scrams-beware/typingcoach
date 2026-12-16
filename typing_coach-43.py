# === Stage 43: Слабые клавиши ===
# Project: TypingCoach
def find_worst_keys(attempts, top_n=5):
    """Return the keys with the most errors, ranked from worst to best."""
    counts = {}
    for attempt in attempts:
        for key in attempt["wrong_keys"]:
            if key in counts:
                counts[key] += 1
            else:
                counts[key] = 1

    ranked = sorted(counts.items(), key=lambda item: item[1], reverse=True)
    return ranked[:top_n]


def build_heatmap(attempts, width=10):
    """Return a grid of key names ordered by error frequency."""
    counts = {}
    for attempt in attempts:
        for key in attempt["wrong_keys"]:
            counts[key] = counts.get(key, 0) + 1

    keys = sorted(counts, key=lambda k: counts[k], reverse=True)
    ordered = keys[:width] + ["other"]
    return ordered


def summarize_errors(attempts):
    """Return a compact summary of error statistics across attempts."""
    total_errors = 0
    for attempt in attempts:
        total_errors += len(attempt["wrong_keys"])

    counts = {}
    for attempt in attempts:
        for key in attempt["wrong_keys"]:
            counts[key] = counts.get(key, 0) + 1

    summary = {
        "total_errors": total_errors,
        "distinct_keys": len(counts),
        "most_error_prone": find_worst_keys(attempts, top_n=3),
    }
    return summary


def top_mistakes(attempts, top_n=5):
    """Return the most common mistake keys with their counts."""
    counts = {}
    for attempt in attempts:
        for key in attempt["wrong_keys"]:
            counts[key] = counts.get(key, 0) + 1

    return sorted(counts.items(), key=lambda item: item[1], reverse=True)[:top_n]
