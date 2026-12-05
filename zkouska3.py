# Příklad 3: Základy OOP (dědičnost, abstrakce, zapouzdření)
# Zadání:
# Vytvořte třídu `Shape` s abstraktní metodou `area`.
# Vytvořte dvě podtřídy: `Rectangle` a `Circle`.
# - `Rectangle` má atributy `width` a `height` a implementuje metodu `area`.
# - `Circle` má atribut `radius` a implementuje metodu `area`.

from abc import ABC, abstractmethod
import math
class Shape(ABC):
    @abstractmethod
    def area(self):
        pass

class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height
class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return math.pi * self.radius ** 2

from unittest.mock import patch, MagicMock, mock_open

# Pytest testy pro Příklad 3
def test_shapes():
    rect = Rectangle(4, 5)
    assert rect.area() == 20

    circle = Circle(3)
    assert round(circle.area(), 2) == 28.27

    with patch("abc.ABC", side_effect=NotImplementedError):
        try:
            shape = Shape()
        except TypeError:
            pass

# Cvičný příklad: Výpočet mzdy zaměstnanců
# Vytvoř abstraktní třídu Employee s abstraktní metodou calculate_pay(self) a dvě podtřídy:

# HourlyEmployee — má atributy name, hourly_rate a hours_worked a vrací self.hourly_rate * self.hours_worked.

# SalariedEmployee — má atributy name a monthly_salary a vrací self.monthly_salary.

from abc import ABC, abstractmethod


class Employee(ABC):
    def __init__(self, name):
        self.name = name

    @abstractmethod
    def calculate_pay(self):
        pass


class HourlyEmployee(Employee):
    # Doplň __init__ a calculate_pay
    pass


class SalariedEmployee(Employee):
    # Doplň __init__ a calculate_pay
    pass

class Rectagle(Shape):
    def__init__(self, height, wight):
    -
        ...

    def__init__
    def__init__(self, height, weight):
        self.height = height
        self.weight = weight
    for
