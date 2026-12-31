# === Stage 64: Система плагинов ===
# Project: TypingCoach
from typing import Callable, Dict, Any, List, Tuple


class PluginRegistry:
    def __init__(self):
        self._plugins: Dict[str, Callable[..., Any]] = {}

    def register(self, name: str, func: Callable[..., Any]) -> None:
        if name in self._plugins:
            raise ValueError(f"Plugin '{name}' is already registered")
        self._plugins[name] = func

    def unregister(self, name: str) -> None:
        self._plugins.pop(name, None)

    def has(self, name: str) -> bool:
        return name in self._plugins

    def available(self) -> List[str]:
        return sorted(self._plugins.keys())

    def call(self, name: str, *args: Any, **kwargs: Any) -> Any:
        if not self.has(name):
            raise KeyError(f"Plugin '{name}' is not available")
        return self._plugins[name](*args, **kwargs)

    def call_all(self, func_name: str, *args: Any, **kwargs: Any) -> List[Any]:
        results: List[Any] = []
        for name in self.available():
            plugin = self._plugins[name]
            if hasattr(plugin, func_name):
                results.append(getattr(plugin, func_name)(*args, **kwargs))
        return results


def create_word_plugin(words: List[str]) -> Callable[..., int]:
    def lookup(word: str) -> int:
        return sum(1 for w in words if w == word)

    return lookup


def create_progress_plugin(total: int, completed: int = 0) -> Callable[..., float]:
    def progress() -> float:
        return (completed / total) if total > 0 else 0.0

    return progress


def main() -> None:
    registry = PluginRegistry()
    registry.register("words", create_word_plugin(["the", "quick", "brown"]))
    registry.register("progress", create_progress_plugin(100, 73))

    print(registry.available())
    print(registry.call("words", "quick"))
    print(registry.call("progress"))
    print(registry.call_all("lookup", "quick"))
    print(registry.has("missing"))
