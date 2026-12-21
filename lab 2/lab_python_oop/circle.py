import math

from .color import FigureColor
from .geom_figure import GeometricFigure


class Circle(GeometricFigure):
    """Класс «Круг»."""

    FIGURE_TYPE = "Круг"

    def __init__(self, radius: float, color: str) -> None:
        self.radius = radius
        self.color = FigureColor(color)

    @classmethod
    def get_figure_type(cls) -> str:
        return cls.FIGURE_TYPE

    def area(self) -> float:
        return math.pi * (self.radius ** 2)

    def __repr__(self) -> str:
        return (
            "Фигура: {}, цвет: {}, радиус: {}, площадь: {:.2f}"
            .format(
                self.get_figure_type(),
                self.color.color,
                self.radius,
                self.area(),
            )
        )