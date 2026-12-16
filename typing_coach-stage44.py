# === Stage 44: Журнал действий ===
# Project: TypingCoach
import logging
import sys


def _get_stream(level):
    if level >= logging.ERROR:
        return sys.stderr
    return sys.stdout


def configure_logging(name, level=logging.INFO, stream=None,
                      format_string=None):
    """Set up a dedicated logger for the TypingCoach action journal.

    Creates (or reconfigures) a logger identified by ``name`` and attaches a
    ``StreamHandler`` to the selected output stream.  The verbosity is controlled
    through the standard :mod:`logging` levels, so callers can raise or lower it
    at runtime with :meth:`logging.getLogger`.

    :param name: logger identifier, e.g. ``"typing_coach.actions"``
    :param level: integer level or one of the :mod:`logging` level constants
    :param stream: file-like object; defaults to stdout/stderr depending on the
        level
    :param format_string: optional custom format; a sensible default is used when
        omitted
    :returns: the configured :class:`logging.Logger` instance
    """
    logger = logging.getLogger(name)
    logger.setLevel(level)

    for handler in list(logger.handlers):
        logger.removeHandler(handler)

    handler = logging.StreamHandler(_get_stream(level))
    handler.setFormatter(logging.Formatter(format_string or
        "%(asctime)s [%(levelname)s] %(name)s: %(message)s"))
    logger.addHandler(handler)
    logger.propagate = False

    return logger


def init_action_logger(name="typing_coach.actions",
                       level=logging.INFO):
    """Convenience wrapper around :func:`configure_logging`.

    Instantiates the journal logger with the conventional TypingCoach namespace
    and lets the caller override the level or output stream through keyword
    arguments.  Returns the ready-to-use logger.
    """
    return configure_logging(name, level=level)


if __name__ == "__main__":
    init_action_logger(level=logging.DEBUG)
    logging.getLogger("typing_coach.actions").debug("journal module loaded")
