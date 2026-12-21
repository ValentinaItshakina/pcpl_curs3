import colorama

from lab_python_oop import Circle, Rectangle, Square


def main() -> None:
    colorama.just_fix_windows_console()
    print(colorama.Fore.CYAN + "=== Проверка классов пакета lab_python_oop ===" + colorama.Style.RESET_ALL)

    n = 11

    rect = Rectangle(n, n, "синий")
    circle = Circle(n, "зелёный")
    square = Square(n, "красный")

    print(rect)
    print(circle)
    print(square)


if __name__ == "__main__":
    main()