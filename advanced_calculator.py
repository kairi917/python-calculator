"""Erweiterte Rechenfunktionen jenseits der vier Grundrechenarten."""

import math


def power(base: float, exponent: float) -> float:
    """Berechnet die Potenz base ** exponent."""
    return base**exponent


def square_root(value: float) -> float:
    """Berechnet die Quadratwurzel einer nichtnegativen Zahl."""
    if value < 0:
        raise ValueError("Quadratwurzel ist nur für nichtnegative Zahlen definiert.")
    return math.sqrt(value)


def modulo(dividend: float, divisor: float) -> float:
    """Gibt den Rest der Division dividend % divisor zurück."""
    if divisor == 0:
        raise ZeroDivisionError("Modulo durch 0 ist nicht definiert.")
    return dividend % divisor


def factorial(n: int) -> int:
    """Berechnet die Fakultät einer nichtnegativen ganzen Zahl."""
    if n < 0:
        raise ValueError("Fakultät ist nur für nichtnegative ganze Zahlen definiert.")
    return math.factorial(n)


def absolute(value: float) -> float:
    """Gibt den Betrag einer Zahl zurück."""
    return abs(value)


def percentage(part: float, whole: float) -> float:
    """Berechnet, wie viel Prozent part von whole ist."""
    if whole == 0:
        raise ZeroDivisionError("Prozentrechnung mit whole = 0 ist nicht definiert.")
    return (part / whole) * 100


def logarithm(value: float, base: float = math.e) -> float:
    """Berechnet den Logarithmus von value zur Basis base (Standard: natürlicher Logarithmus)."""
    if value <= 0:
        raise ValueError("Logarithmus ist nur für positive Zahlen definiert.")
    if base <= 0 or base == 1:
        raise ValueError("Die Basis muss positiv und ungleich 1 sein.")
    return math.log(value, base)


def gcd(a: int, b: int) -> int:
    """Berechnet den größten gemeinsamen Teiler zweier ganzer Zahlen."""
    return math.gcd(a, b)


def lcm(a: int, b: int) -> int:
    """Berechnet das kleinste gemeinsame Vielfache zweier ganzer Zahlen."""
    return math.lcm(a, b)
