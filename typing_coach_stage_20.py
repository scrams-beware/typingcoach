# === Stage 20: Скользящее среднее ===
# Project: TypingCoach
"""TypingCoach: moving-average helpers for numeric exercise statistics."""

from collections import deque


def moving_average(values, window):
    """Return a list of moving averages of `values` using `window` size.

    Each entry is the mean of up to `window` most recent values. If `window`
    is smaller than the number of available values, the first entries use
    fewer elements. Returns an empty list when `values` is empty.
    """
    if window is None or window <= 0:
        raise ValueError("window must be a positive integer")

    if not values:
        return []

    window = int(window)
    average = []
    buffer = deque(maxlen=window)

    for value in values:
        buffer.append(value)
        average.append(sum(buffer) / len(buffer))

    return average


def cumulative_average(values):
    """Return the running (cumulative) average of `values`.

    The i-th result equals the mean of the first i+1 values. Returns an empty
    list when `values` is empty.
    """
    if not values:
        return []

    total = 0
    average = []

    for value in values:
        total += value
        average.append(total / (len(average) + 1))

    return average


def smooth_metric(values, window):
    """Combine cumulative and moving averages for a stable trend line.

    Uses the cumulative average as the base, then applies a moving average
    over the cumulative series to reduce short-term noise. Useful for a
    smooth display of a numeric exercise metric like WPM or accuracy.
    """
    cumulative = cumulative_average(values)
    return moving_average(cumulative, window)


def percent_change(reference, current):
    """Return the percentage change from `reference` to `current`.

    Returns 0.0 when `reference` is zero to avoid division by zero.
    """
    if reference == 0:
        return 0.0
    return (current - reference) / reference * 100.0


def rolling_metric(values, window):
    """Return the last `window` values of `values` as a list.

    If fewer than `window` values are available, returns all of them. This
    is handy for displaying recent exercise results in a progress view.
    """
    if window is None or window <= 0:
        raise ValueError("window must be a positive integer")

    window = int(window)
    if not values:
        return []

    return list(values[-window:])
