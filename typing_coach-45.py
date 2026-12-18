# === Stage 45: Буфер журнала ===
# Project: TypingCoach
from collections import deque

MAX_LOG_MESSAGES = 1000

class LogBuffer:
    def __init__(self, capacity=MAX_LOG_MESSAGES):
        self._messages = deque(maxlen=capacity)

    def add(self, message):
        self._messages.append(message)

    def get(self, index=0):
        if index < 0 or index >= len(self._messages):
            raise IndexError("Log index out of range")
        return self._messages[index]

    def __len__(self):
        return len(self._messages)

    def __iter__(self):
        return iter(list(self._messages))
