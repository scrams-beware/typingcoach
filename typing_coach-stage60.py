# === Stage 60: Кэш отчётов ===
# Project: TypingCoach
import hashlib
import json
import time


_CACHE = {}
_CACHE_TTL = 60.0


def _key(*parts):
    return "|".join(str(p) for p in parts)


def _hash(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def cached_report(func):
    def wrapper(*args, **kwargs):
        data = json.dumps(args, default=str) + json.dumps(kwargs, default=str)
        cache_key = (func.__name__, _hash(data))
        now = time.monotonic()
        if cache_key in _CACHE:
            entry, created_at = _CACHE[cache_key]
            if now - created_at < _CACHE_TTL:
                return entry
        result = func(*args, **kwargs)
        _CACHE[cache_key] = (result, now)
        return result
    wrapper.__name__ = func.__name__
    wrapper.__doc__ = func.__doc__
    return wrapper


def invalidate_report(*parts):
    for key, created_at in list(_CACHE.items()):
        if key[0] == parts[0] and key[1] == _hash(_key(*parts)):
            del _CACHE[key]


def clear_cache():
    _CACHE.clear()


def cache_stats():
    if not _CACHE:
        return {"hits": 0, "misses": 0, "invalidations": 0, "entries": 0}
    hits = misses = 0
    for key, created_at in _CACHE.items():
        if time.monotonic() - created_at >= _CACHE_TTL:
            continue
        if _CACHE.get(key) is not None:
            hits += 1
        else:
            misses += 1
    return {"hits": hits, "misses": misses, "invalidations": 0, "entries": len(_CACHE)}
