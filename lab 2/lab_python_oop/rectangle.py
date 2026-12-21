from .color import FigureColor
from .geom_figure import GeometricFigure


class Rectangle(GeometricFigure):
    """Класс «Прямоугольник»."""

    FIGURE_TYPE = "Прямоугольник"

    def __init__(self, width: float, height: float, color: str) -> None:
        self.width = width
        self.height = height
        self.color = FigureColor(color)

    @classmethod
    def get_figure_type(cls) -> str:
        return cls.FIGURE_TYPE

    def area(self) -> float:
        return self.width * self.height

    def __repr__(self) -> str:
        return (
            "Фигура: {}, цвет: {}, ширина: {}, высота: {}, площадь: {:.2f}"
            .format(
                self.get_figure_type(),
                self.color.color,
                self.width,
                self.height,
                self.area(),
            )
        )