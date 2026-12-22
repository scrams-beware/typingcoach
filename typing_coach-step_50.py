# === Stage 50: Алиасы команд ===
# Project: TypingCoach
import re
import shlex
from collections import OrderedDict


class TypingCoachAliases:
    """Command aliases and user shortcuts for the TypingCoach CLI."""

    def __init__(self):
        self._builtin_aliases = OrderedDict()
        self._user_aliases = OrderedDict()
        self._load_builtin_aliases()

    def _load_builtin_aliases(self):
        self._builtin_aliases = OrderedDict([
            ("start", self._cmd_start),
            ("new", self._cmd_start),
            ("help", self._cmd_help),
            ("h", self._cmd_help),
            ("quit", self._cmd_quit),
            ("exit", self._cmd_quit),
        ])

    def register(self, name, handler):
        """Register a user alias mapping a command name to a handler."""
        if not name:
            return
        self._user_aliases[name] = handler

    def resolve(self, command):
        """Resolve a raw command string to a handler and its arguments.

        Returns a tuple ``(handler, args)`` or ``None`` when unknown.
        """
        stripped = command.strip()
        if not stripped:
            return None

        tokens = shlex.split(stripped)
        if not tokens:
            return None

        keyword, raw_args = tokens[0], tokens[1:]

        for name, handler in self._builtin_aliases.items():
            if self._matches(name, keyword):
                return handler, self._parse_args(name, raw_args)

        for name, handler in self._user_aliases.items():
            if self._matches(name, keyword):
                return handler, self._parse_args(name, raw_args)

        return None

    @staticmethod
    def _matches(alias, keyword):
        if alias == keyword:
            return True
        return re.fullmatch(r"^\s*" + re.escape(alias) + r"\s*$", keyword) is not None

    @staticmethod
    def _parse_args(alias, raw_args):
        if alias in ("start", "new"):
            return raw_args
        if alias == "help":
            return raw_args or ["--usage"]
        if alias in ("quit", "exit"):
            return []
        return list(raw_args)

    def builtin_aliases(self):
        return dict(self._builtin_aliases)

    def user_aliases(self):
        return dict(self._user_aliases)
