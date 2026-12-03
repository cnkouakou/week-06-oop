import inspect

from readers import read_lines


def test_read_lines_is_a_generator(tmp_path):
    path = tmp_path / "notes.txt"
    path.write_text("one\ntwo\n", encoding="utf-8")
    gen = read_lines(path)
    assert inspect.isgenerator(gen)
    # ...and it produces lines lazily, one pull at a time.
    assert next(gen) == "one"
    assert next(gen) == "two"


def test_read_lines_yields_lines_without_newlines(tmp_path):
    path = tmp_path / "notes.txt"
    path.write_text("alpha\nbeta\ngamma\n", encoding="utf-8")
    assert list(read_lines(path)) == ["alpha", "beta", "gamma"]


def test_read_lines_last_line_without_newline(tmp_path):
    path = tmp_path / "notes.txt"
    path.write_text("first\nlast", encoding="utf-8")
    assert list(read_lines(path)) == ["first", "last"]


def test_read_lines_empty_file(tmp_path):
    path = tmp_path / "empty.txt"
    path.write_text("", encoding="utf-8")
    assert list(read_lines(path)) == []
