"""Week 6: lazy file reading with a generator."""


def read_lines(path):
    """Yield the lines of the text file at ``path``, one at a time.

    Each yielded line has its trailing newline removed. The file must
    be read lazily, line by line — this is a generator function, not
    a function that reads everything and returns a list, so it can
    handle files far too large to fit in memory.
    """
    # TODO: open the file and yield each line without its newline.
    raise NotImplementedError
    yield  # unreachable for now — its presence makes this a generator function
