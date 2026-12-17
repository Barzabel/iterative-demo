"""Проверка арифметики независимо от командной строки."""

import pytest

from src import calculator as calc


@pytest.mark.parametrize("a,b,expected", [(2, 3, 5), (-1, 1, 0), (0, 0, 0), (0.1, 0.2, 0.3)])
def test_add(a, b, expected):
    assert calc.add(a, b) == pytest.approx(expected)


@pytest.mark.parametrize("a,b,expected", [(5, 3, 2), (0, 5, -5), (-1, -4, 3)])
def test_subtract(a, b, expected):
    assert calc.subtract(a, b) == expected


@pytest.mark.parametrize("a,b,expected", [(3, 4, 12), (-2, 3, -6), (0, 100, 0)])
def test_multiply(a, b, expected):
    assert calc.multiply(a, b) == expected
