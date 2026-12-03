import math

import pytest

from shapes import Circle, Rectangle, Shape


def test_circle_area():
    assert Circle(1).area() == pytest.approx(math.pi)
    assert Circle(3).area() == pytest.approx(math.pi * 9)


def test_rectangle_area():
    assert Rectangle(4, 5).area() == 20
    assert Rectangle(2.5, 4).area() == pytest.approx(10.0)


def test_shapes_are_shape_instances():
    assert isinstance(Circle(1), Shape)
    assert isinstance(Rectangle(1, 2), Shape)


def test_base_shape_area_is_not_implemented():
    with pytest.raises(NotImplementedError):
        Shape().area()


@pytest.mark.parametrize("bad", [0, -1])
def test_circle_rejects_non_positive_radius(bad):
    with pytest.raises(ValueError):
        Circle(bad)


@pytest.mark.parametrize("width,height", [(0, 5), (5, 0), (-1, 5), (5, -2)])
def test_rectangle_rejects_non_positive_sides(width, height):
    with pytest.raises(ValueError):
        Rectangle(width, height)
