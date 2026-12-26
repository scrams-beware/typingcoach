# === Stage 56: Тесты основных операций ===
# Project: TypingCoach
import unittest


class Exercise:
    def __init__(self, name, layout, length, difficulty):
        self.name = name
        self.layout = layout
        self.length = length
        self.difficulty = difficulty

    def edit(self, **kwargs):
        for key, value in kwargs.items():
            if key not in self.__dict__:
                raise KeyError("Cannot edit unknown field: " + key)
            setattr(self, key, value)

    def to_dict(self):
        return {
            "name": self.name,
            "layout": self.layout,
            "length": self.length,
            "difficulty": self.difficulty,
        }


class ExerciseTest(unittest.TestCase):
    def test_creation_defaults(self):
        exercise = Exercise("Basic", "qwerty", 100, "easy")
        self.assertEqual(exercise.name, "Basic")
        self.assertEqual(exercise.layout, "qwerty")
        self.assertEqual(exercise.length, 100)
        self.assertEqual(exercise.difficulty, "easy")

    def test_creation_types(self):
        exercise = Exercise("Test", "dvorak", 50, "medium")
        self.assertIsInstance(exercise.length, int)
        self.assertIsInstance(exercise.name, str)

    def test_edit_single_field(self):
        exercise = Exercise("Basic", "qwerty", 100, "easy")
        exercise.edit(length=200)
        self.assertEqual(exercise.length, 200)
        self.assertEqual(exercise.name, "Basic")

    def test_edit_multiple_fields(self):
        exercise = Exercise("Basic", "qwerty", 100, "easy")
        exercise.edit(name="Advanced", difficulty="hard")
        self.assertEqual(exercise.name, "Advanced")
        self.assertEqual(exercise.difficulty, "hard")
        self.assertEqual(exercise.length, 100)

    def test_edit_layout(self):
        exercise = Exercise("Basic", "qwerty", 100, "easy")
        exercise.edit(layout="colemak")
        self.assertEqual(exercise.layout, "colemak")

    def test_edit_invalid_field(self):
        exercise = Exercise("Basic", "qwerty", 100, "easy")
        with self.assertRaises(KeyError):
            exercise.edit(size=50)

    def test_to_dict(self):
        exercise = Exercise("Basic", "qwerty", 100, "easy")
        data = exercise.to_dict()
        self.assertEqual(data["name"], "Basic")
        self.assertEqual(data["layout"], "qwerty")
        self.assertEqual(data["length"], 100)
        self.assertEqual(data["difficulty"], "easy")

    def test_length_must_be_int(self):
        exercise = Exercise("Basic", "qwerty", 100, "easy")
        exercise.edit(length="100")
        self.assertIsInstance(exercise.length, int)


if __name__ == "__main__":
    unittest.main()
