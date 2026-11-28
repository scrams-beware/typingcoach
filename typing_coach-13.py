# === Stage 13: Избранное ===
# Project: TypingCoach
import random
from dataclasses import dataclass, field
from typing import List, Optional


@dataclass
class Exercise:
    name: str
    layout: str
    length: int
    difficulty: str
    is_favorite: bool = False
    favorite_order: int = -1


class FavoriteManager:
    def __init__(self):
        self._favorites: List[Exercise] = []
        self._order_counter = 0

    def toggle_favorite(self, exercise: Exercise) -> bool:
        index = self._find(exercise)
        if index is None:
            self._add(exercise)
            return True
        self._favorites.pop(index)
        return False

    def is_favorite(self, exercise: Exercise) -> bool:
        return self._find(exercise) is not None

    def set_favorite(self, exercise: Exercise, is_favorite: bool) -> None:
        if is_favorite and not self.is_favorite(exercise):
            self._add(exercise)
        elif not is_favorite and self.is_favorite(exercise):
            self._remove(exercise)

    def favorites(self) -> List[Exercise]:
        return list(self._favorites)

    def favorite_count(self) -> int:
        return len(self._favorites)

    def remove_favorite(self, exercise: Exercise) -> bool:
        index = self._find(exercise)
        if index is None:
            return False
        self._favorites.pop(index)
        return True

    def _find(self, exercise: Exercise) -> Optional[int]:
        for index, candidate in enumerate(self._favorites):
            if (
                candidate.name == exercise.name
                and candidate.layout == exercise.layout
                and candidate.length == exercise.length
                and candidate.difficulty == exercise.difficulty
            ):
                return index
        return None

    def _add(self, exercise: Exercise) -> None:
        exercise.is_favorite = True
        exercise.favorite_order = self._order_counter
        self._order_counter += 1
        self._favorites.append(exercise)

    def _remove(self, exercise: Exercise) -> None:
        index = self._find(exercise)
        if index is not None:
            self._favorites[index].is_favorite = False
            self._favorites.pop(index)
