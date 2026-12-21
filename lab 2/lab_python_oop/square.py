from .rectangle import Rectangle


class Square(Rectangle):
    """Класс «Квадрат», наследуемый от «Прямоугольника»."""

    FIGURE_TYPE = "Квадрат"

    def __init__(self, side: float, color: str) -> None:
        super().__init__(side, side, color)
        self.side = side

    def __repr__(self) -> str:
        return (
            "Фигура: {}, цвет: {}, сторона: {}, площадь: {:.2f}"
            .format(
                self.get_figure_type(),
                self.color.color,
                self.side,
                self.area(),
            )
        )