"""Star patterns built with for loops."""


def triangle(n):
    for i in range(1, n + 1):
        print("*" * i)


def pyramid(n):
    for i in range(n):
        print(" " * (n - i - 1) + "*" * (2 * i + 1))


def upside_down(n):
    for i in range(n - 1, -1, -1):
        print(" " * (n - i - 1) + "*" * (2 * i + 1))


def christmas_tree(n):
    pyramid(n)
    for _ in range(2):
        print(" " * (n - 2) + "|||")


def diamond(n):
    pyramid(n)
    for i in range(n - 2, -1, -1):
        print(" " * (n - i - 1) + "*" * (2 * i + 1))


def pyramid_nested_loops(n):
    """Same as pyramid(), but with nested loops and no string multiplication."""
    for i in range(n):
        for _ in range(n - i - 1):
            print(" ", end="")
        for _ in range(2 * i + 1):
            print("*", end="")
        print()


if __name__ == "__main__":
    n = 5
    for name, shape in [
        ("Triangle", triangle),
        ("Pyramid", pyramid),
        ("Pyramid (nested loops)", pyramid_nested_loops),
        ("Upside-down", upside_down),
        ("Christmas tree", christmas_tree),
        ("Diamond", diamond),
    ]:
        print(f"--- {name} ---")
        shape(n)
        print()
