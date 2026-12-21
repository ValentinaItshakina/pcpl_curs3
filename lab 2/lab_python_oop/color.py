class FigureColor:
    """Класс «Цвет фигуры»."""

    def __init__(self, color: str) -> None:
        self._color = color

    @property
    def color(self) -> str:
        return self._color

    @color.setter
    def color(self, value: str) -> None:
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Цвет должен быть непустой строкой.")
        self._color = value