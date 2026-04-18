def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        raise ValueError("No se puede dividir entre cero.")
    return a / b


def power(a, b):
    return a ** b


def factorial(n):
    if n < 0:
        raise ValueError("No existe factorial para negativos.")
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result


if __name__ == "__main__":
    print("Bienvenido a la Calculadora")