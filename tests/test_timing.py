from timing import timer


@timer
def add(a, b):
    return a + b


@timer
def greet(name):
    return f"Hello, {name}!"


def test_timer_preserves_return_value():
    assert add(2, 3) == 5
    assert greet("Ada") == "Hello, Ada!"


def test_timer_preserves_function_name():
    assert add.__name__ == "add"
    assert greet.__name__ == "greet"


def test_timer_result_is_callable():
    assert callable(add)
    assert callable(greet)
