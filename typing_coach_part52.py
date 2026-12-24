# === Stage 52: Постраничная навигация ===
# Project: TypingCoach
from __future__ import annotations


class Page:
    """A single page in the exercise navigation."""

    __slots__ = ("index", "total", "title")

    def __init__(self, index: int, total: int, title: str) -> None:
        self.index = index
        self.total = total
        self.title = title

    @property
    def is_first(self) -> bool:
        return self.index <= 0

    @property
    def is_last(self) -> bool:
        return self.index >= self.total - 1

    def advance(self) -> Page:
        return Page(self.index + 1, self.total, self.title)

    def retreat(self) -> Page:
        return Page(self.index - 1, self.total, self.title)

    def __eq__(self, other: object) -> bool:
        return (
            isinstance(other, Page)
            and self.index == other.index
            and self.total == other.total
        )

    def __repr__(self) -> str:
        return f"Page(index={self.index}, total={self.total})"


class Paginator:
    """Page navigation that never touches the real terminal."""

    def __init__(self, total: int) -> None:
        if total < 1:
            raise ValueError("total must be at least 1")
        self.total = total
        self._current = Page(0, total, "")

    @property
    def current(self) -> Page:
        return self._current

    @property
    def progress(self) -> float:
        return self._current.index / (self.total - 1) if self.total > 1 else 1.0

    def go_next(self) -> Page:
        if self._current.is_last:
            return self._current
        return self._current.advance()

    def go_previous(self) -> Page:
        if self._current.is_first:
            return self._current
        return self._current.retreat()

    def jump_to(self, index: int) -> Page:
        if not 0 <= index < self.total:
            raise IndexError(f"index {index} out of range 0..{self.total - 1}")
        return Page(index, self.total, self._current.title)

    def reset(self) -> Page:
        self._current = Page(0, self.total, self._current.title)
        return self._current

    def __iter__(self):
        page = self._current
        while not page.is_last:
            yield page
            page = self.go_next()
        yield page
