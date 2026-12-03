"""Week 6: a small shape hierarchy — Shape, Circle and Rectangle."""


class Shape:
    """Base class for shapes. Subclasses implement ``area()``."""

    def area(self):
        raise NotImplementedError


class Circle(Shape):
    """``Circle(radius)`` — the radius must be positive (ValueError
    otherwise). ``area()`` returns ``math.pi * radius ** 2``.
    """

    def __init__(self, radius):
        raise NotImplementedError

    def area(self):
        raise NotImplementedError


class Rectangle(Shape):
    """``Rectangle(width, height)`` — both sides must be positive
    (ValueError otherwise). ``area()`` returns ``width * height``.
    """

    def __init__(self, width, height):
        raise NotImplementedError

    def area(self):
        raise NotImplementedError
