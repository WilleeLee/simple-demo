#!/usr/bin/env python3
"""A simple demo project."""


def greet(name: str) -> str:
    return f"Hello, {name}!"


def add(a: int, b: int) -> int:
    return a + b


def main():
    print(greet("World"))
    print(f"1 + 2 = {add(1, 2)}")


if __name__ == "__main__":
    main()
