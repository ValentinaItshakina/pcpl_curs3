from abc import ABC, abstractmethod


class GeometricFigure(ABC):
    """Абстрактный класс «Геометрическая фигура»."""

    @abstractmethod
    def area(self) -> float:
        """Вычисляет площадь фигуры."""
        raise NotImplementedError