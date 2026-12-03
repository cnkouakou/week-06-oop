"""Week 6: a @timer decorator."""

import functools  # noqa: F401  (hint: functools.wraps keeps the original name)
import time  # noqa: F401  (hint: time.perf_counter measures elapsed time)


def timer(func):
    """Decorator that prints how long the wrapped call took.

    The decorated function keeps its original name and returns exactly
    what the original function returns — only the timing printout is
    added.

    Example:
        @timer
        def add(a, b):
            return a + b

        add(2, 3)   # prints the elapsed time, and returns 5
    """
    raise NotImplementedError
