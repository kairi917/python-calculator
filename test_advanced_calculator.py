"""Tests für die erweiterten Rechenfunktionen."""

import math

import pytest

from advanced_calculator import (
    absolute,
    factorial,
    gcd,
    lcm,
    logarithm,
    modulo,
    percentage,
    power,
    show_examples,
    square_root,
)


def test_power() -> None:
    """Potenzrechnung liefert das erwartete Ergebnis."""
    assert power(2, 3) == 8
    assert power(9, 0.5) == 3


def test_square_root() -> None:
    """Quadratwurzel und Ablehnung negativer Werte."""
    assert square_root(9) == 3
    with pytest.raises(ValueError):
        square_root(-1)


def test_modulo() -> None:
    """Modulo und Ablehnung einer Division durch 0."""
    assert modulo(10, 3) == 1
    with pytest.raises(ZeroDivisionError):
        modulo(5, 0)


def test_factorial() -> None:
    """Fakultät und Ablehnung negativer Werte."""
    assert factorial(5) == 120
    assert factorial(0) == 1
    with pytest.raises(ValueError):
        factorial(-1)


def test_absolute() -> None:
    """Betrag einer negativen und einer positiven Zahl."""
    assert absolute(-7) == 7
    assert absolute(4) == 4


def test_percentage() -> None:
    """Prozentanteil und Ablehnung von whole = 0."""
    assert percentage(25, 200) == 12.5
    with pytest.raises(ZeroDivisionError):
        percentage(1, 0)


def test_logarithm() -> None:
    """Natürlicher Logarithmus, beliebige Basis und ungültige Eingaben."""
    assert logarithm(math.e) == pytest.approx(1)
    assert logarithm(100, 10) == pytest.approx(2)
    with pytest.raises(ValueError):
        logarithm(0)
    with pytest.raises(ValueError):
        logarithm(10, 1)


def test_gcd_and_lcm() -> None:
    """Größter gemeinsamer Teiler und kleinstes gemeinsames Vielfaches."""
    assert gcd(12, 18) == 6
    assert lcm(4, 6) == 12


def test_show_examples(capsys: pytest.CaptureFixture[str]) -> None:
    """Die Beispielausgabe nennt jede Funktion und ihr Ergebnis."""
    show_examples()
    output = capsys.readouterr().out
    assert "power(2, 10) = 1024" in output
    assert "factorial(6) = 720" in output
    assert "lcm(8, 12) = 24" in output
