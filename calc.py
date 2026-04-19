# Автор: Сидоркин Евгений

import math


def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def sqrt(x):
    return math.sqrt(x)

if __name__ == "__main__":
    print("Простой калькулятор запущен.")
    print(f"2 + 2 = {add(2, 2)}")
    print(f"5 - 3 = {subtract(5, 3)}")
    print(f"4 * 7 = {multiply(4, 7)}")
    print(f"Корень числа 16 = {sqrt(16)}")

