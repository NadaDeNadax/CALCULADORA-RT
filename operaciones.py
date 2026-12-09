"""
operaciones.py
Funciones matemáticas de la calculadora.
Práctica 2 - Ampliación de la calculadora (SIS2420B)

Este archivo NO imprime nada ni pide datos al usuario: solo calcula.
Cuando una operación no es válida lanza un error (ValueError o
ZeroDivisionError) con un mensaje claro. El archivo calculadora.py
captura ese error y se lo muestra al usuario.
"""

import math
from decimal import Decimal, ROUND_HALF_UP, InvalidOperation

# Límites para que el programa no se quede "pensando" demasiado tiempo
FACTORIAL_MAXIMO = 1000
DECIMALES_MAXIMOS = 15


# ---------------------------------------------------------------
#  Función auxiliar
# ---------------------------------------------------------------
def _como_entero(valor):
    """Devuelve el valor como int si es entero (5 o 5.0). Si no, devuelve None."""
    if isinstance(valor, bool):
        return None
    if isinstance(valor, int):
        return valor
    if isinstance(valor, float) and valor.is_integer():
        return int(valor)
    return None


# ---------------------------------------------------------------
#  Operaciones básicas (base de la calculadora)
# ---------------------------------------------------------------
def suma(a, b):
    return a + b


def resta(a, b):
    return a - b


def multiplicacion(a, b):
    return a * b


def division(dividendo, divisor):
    """Divide dos números. No permite dividir entre cero."""
    if divisor == 0:
        raise ZeroDivisionError("No se puede dividir entre cero.")
    return dividendo / divisor


# ---------------------------------------------------------------
#  Funcionalidades obligatorias
# ---------------------------------------------------------------
def potencia(base, exponente):
    """Calcula base ** exponente (exponente positivo, negativo o cero)."""
    if base == 0 and exponente == 0:
        raise ValueError("0 elevado a 0 es una forma indeterminada.")
    if base == 0 and exponente < 0:
        raise ZeroDivisionError(
            "0 elevado a un exponente negativo equivale a dividir entre cero."
        )
    if base < 0 and not float(exponente).is_integer():
        raise ValueError(
            "Una base negativa con exponente decimal no tiene resultado real."
        )
    try:
        return base ** exponente
    except OverflowError:
        raise ValueError("El resultado es demasiado grande para calcularlo.") from None


def modulo(dividendo, divisor):
    """Devuelve el residuo de dividir dividendo entre divisor."""
    if divisor == 0:
        raise ZeroDivisionError("No se puede calcular el módulo con divisor cero.")
    return dividendo % divisor


def raiz_cuadrada(numero):
    """Calcula la raíz cuadrada. No acepta números negativos."""
    if numero < 0:
        raise ValueError("No existe la raíz cuadrada real de un número negativo.")
    return math.sqrt(numero)


def porcentaje(porcentaje_a_calcular, cantidad):
    """Calcula el porcentaje de una cantidad. Ejemplo: 15 % de 200 = 30."""
    return cantidad * porcentaje_a_calcular / 100


def valor_absoluto(numero):
    """Devuelve el valor absoluto (el número sin su signo)."""
    return abs(numero)


def factorial(numero):
    """Calcula el factorial de un entero no negativo (5! = 120)."""
    entero = _como_entero(numero)
    if entero is None:
        raise ValueError("El factorial solo se calcula para números enteros (sin decimales).")
    if entero < 0:
        raise ValueError("El factorial no está definido para números negativos.")
    if entero > FACTORIAL_MAXIMO:
        raise ValueError(f"Por rendimiento, el factorial se limita a {FACTORIAL_MAXIMO} como máximo.")
    return math.factorial(entero)


def promedio(numeros):
    """Calcula el promedio de una lista de números (cantidad variable)."""
    if len(numeros) == 0:
        raise ValueError("Debes introducir al menos un número para calcular el promedio.")
    return sum(numeros) / len(numeros)


def redondear(valor, decimales):
    """Redondea 'valor' a la cantidad de decimales indicada (0.5 sube: 2.5 -> 3)."""
    cantidad = _como_entero(decimales)
    if cantidad is None or cantidad < 0:
        raise ValueError("La cantidad de decimales debe ser un entero no negativo.")
    if cantidad > DECIMALES_MAXIMOS:
        raise ValueError(f"Por precisión, el máximo permitido es {DECIMALES_MAXIMOS} decimales.")
    try:
        cuantizador = Decimal(1).scaleb(-cantidad)  # 2 decimales -> 0.01
        return float(Decimal(str(valor)).quantize(cuantizador, rounding=ROUND_HALF_UP))
    except InvalidOperation:
        raise ValueError(
            "El número es demasiado grande para redondearlo con esa cantidad de decimales."
        ) from None
