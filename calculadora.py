"""
calculadora.py
Menú interactivo y comunicación con el usuario.
Práctica 2 - Ampliación de la calculadora (SIS2420B)

Este archivo se encarga de:
  - mostrar el menú y los resultados,
  - pedir los datos y validar que sean números,
  - repetir operaciones hasta que el usuario decida salir,
  - guardar, mostrar y limpiar el historial.

Los cálculos matemáticos están en operaciones.py.
Para ejecutar:  python calculadora.py
"""

import math
import os
import random
import re

import operaciones

# ---------------------------------------------------------------
#  Colores y estilo (rosa, negro y celeste con efecto glitch)
# ---------------------------------------------------------------
if os.name == "nt":
    os.system("")  # activa los colores ANSI en la consola de Windows

ROSA = "\033[38;5;213m"
CELESTE = "\033[38;5;51m"
ERROR = "\033[30;48;5;213m"  # texto negro sobre fondo rosa
NEGRITA = "\033[1m"
RESET = "\033[0m"

# ---------------------------------------------------------------
#  Datos del programa (viven mientras el programa está abierto)
# ---------------------------------------------------------------
historial = []            # cada elemento: (operación, valores, resultado)
ultimo_resultado = None   # sirve para redondear el último resultado


# ---------------------------------------------------------------
#  Presentación
# ---------------------------------------------------------------
def glitch(texto, probabilidad=0.15):
    """Cambia al azar algunas letras por símbolos para dar efecto glitch."""
    simbolos = "▓▒░#@%&/"
    resultado = ""
    for letra in texto:
        if letra != " " and random.random() < probabilidad:
            resultado += random.choice(simbolos)
        else:
            resultado += letra
    return resultado


def mostrar_titulo():
    titulo = "CALCULADORA RT"
    print()
    print(f"{CELESTE}   ▄▀▄ {glitch(titulo)} ▄▀▄{RESET}")
    print(f"{ROSA}{NEGRITA} ▓▒░ {titulo} ░▒▓{RESET}")
    print(f"{CELESTE}   ▀▄▀ {glitch(titulo)} ▀▄▀{RESET}")
    print(f"{ROSA}  Práctica 2 - SIS2420B{RESET}")


def mostrar_menu():
    linea = f"{ROSA}{'═' * 40}{RESET}"
    print()
    print(linea)
    print(f"{CELESTE}{NEGRITA}   MENÚ PRINCIPAL{RESET}")
    print(linea)
    for seccion, claves in MENU:
        print(f"{ROSA} ░▒ {seccion}{RESET}")
        for clave in claves:
            print(f"   {CELESTE}[{clave:>2}]{RESET} {ACCIONES[clave][0]}")
    print(f"{ROSA} ░▒ SALIR{RESET}")
    print(f"   {CELESTE}[ 0]{RESET} Salir")
    print(linea)


def mostrar_error(mensaje):
    print(f"{ERROR} ✖ ERROR {RESET} {ROSA}{mensaje}{RESET}")


def mostrar_resultado(texto):
    print(f"{CELESTE} ✔ Resultado: {NEGRITA}{texto}{RESET}")


def formatear(valor):
    """Quita decimales innecesarios: 30.0 -> '30' y 0.30000000000000004 -> '0.3'."""
    if isinstance(valor, int):
        return str(valor)
    if isinstance(valor, float):
        if valor.is_integer() and abs(valor) < 1e15:
            return str(int(valor))
        return f"{valor:.12g}"
    return str(valor)


# ---------------------------------------------------------------
#  Entrada de datos con validación
# ---------------------------------------------------------------
def preguntar(mensaje):
    print(f"{CELESTE}{mensaje}{RESET}", end="")
    return input().strip()


def leer_numero(mensaje, permitir_vacio=False):
    """Pide un número y vuelve a preguntar hasta que sea válido."""
    while True:
        crudo = preguntar(mensaje)
        if crudo == "" and permitir_vacio:
            return None
        if "_" in crudo:
            mostrar_error("Entrada no válida: no uses guion bajo (_) en los números.")
            continue
        if re.fullmatch(r"[+-]?[1-9]\d{0,2}(,\d{3})+", crudo):
            mostrar_error(
                "Entrada ambigua: ¿1,500 es 1.5 o 1500? Escribe 1.5 o 1500 (sin separador de miles)."
            )
            continue
        texto = crudo.replace(",", ".")  # acepta 3,5 y 3.5
        try:
            numero = float(texto)
        except ValueError:
            mostrar_error("Entrada no válida: escribe un número (ejemplo: 12 o 3.5).")
            continue
        if not math.isfinite(numero):  # float() acepta 'nan' e 'inf'
            mostrar_error("Entrada no válida: escribe un número normal.")
            continue
        return numero


def pausa():
    print(f"\n{ROSA}Presiona Enter para volver al menú...{RESET}", end="")
    input()


# ---------------------------------------------------------------
#  Ejecución de cálculos + historial
# ---------------------------------------------------------------
def ejecutar(nombre, valores, funcion, *argumentos, decimales=None):
    """
    Llama a la función matemática, muestra el resultado y lo guarda en el
    historial. Si la operación no es válida, muestra el error y no guarda nada.
    """
    global ultimo_resultado
    try:
        resultado = funcion(*argumentos)
    except (ValueError, ZeroDivisionError) as error:
        mostrar_error(str(error))
        return
    except OverflowError:
        mostrar_error("El resultado es demasiado grande para calcularlo.")
        return

    if isinstance(resultado, float) and not math.isfinite(resultado):
        mostrar_error("El resultado es demasiado grande para mostrarse.")
        return

    if decimales is None:
        texto = formatear(resultado)
    else:
        texto = f"{resultado:.{decimales}f}"  # conserva los ceros: 3.10

    historial.append((nombre, valores, texto))
    ultimo_resultado = resultado
    mostrar_resultado(texto)


# ---------------------------------------------------------------
#  Opciones del menú
# ---------------------------------------------------------------
def operacion_binaria(nombre, simbolo, funcion, texto1, texto2):
    """Sirve para las operaciones que usan dos números."""
    a = leer_numero(texto1)
    b = leer_numero(texto2)
    ejecutar(nombre, f"{formatear(a)} {simbolo} {formatear(b)}", funcion, a, b)


def opcion_raiz_cuadrada():
    n = leer_numero("Número: ")
    ejecutar("Raíz cuadrada", f"√{formatear(n)}", operaciones.raiz_cuadrada, n)


def opcion_porcentaje():
    p = leer_numero("Porcentaje (ejemplo: 15): ")
    c = leer_numero("Cantidad (ejemplo: 200): ")
    ejecutar("Porcentaje", f"{formatear(p)}% de {formatear(c)}", operaciones.porcentaje, p, c)


def opcion_valor_absoluto():
    n = leer_numero("Número: ")
    ejecutar("Valor absoluto", f"|{formatear(n)}|", operaciones.valor_absoluto, n)


def opcion_factorial():
    n = leer_numero("Número entero no negativo: ")
    ejecutar("Factorial", f"{formatear(n)}!", operaciones.factorial, n)


def opcion_promedio():
    print(f"{ROSA}Escribe los números uno por uno. Enter vacío para terminar.{RESET}")
    numeros = []
    while True:
        n = leer_numero(f"Número {len(numeros) + 1}: ", permitir_vacio=True)
        if n is None:
            break
        numeros.append(n)
    valores = ", ".join(formatear(n) for n in numeros)
    ejecutar("Promedio", valores, operaciones.promedio, numeros)


def opcion_redondeo():
    if ultimo_resultado is None:
        valor = leer_numero("Número a redondear: ")
    else:
        valor = leer_numero(
            f"Número a redondear (Enter = último resultado {formatear(ultimo_resultado)}): ",
            permitir_vacio=True,
        )
        if valor is None:
            valor = ultimo_resultado
    decimales = leer_numero("Cantidad de decimales: ")
    # int(decimales) solo se usa si la operación fue válida (si no, ya falló antes)
    ejecutar(
        "Redondeo",
        f"{formatear(valor)} a {formatear(decimales)} decimales",
        operaciones.redondear,
        valor,
        decimales,
        decimales=int(decimales),
    )


def ver_historial():
    if not historial:
        print(f"{ROSA} El historial está vacío. Realiza una operación primero.{RESET}")
        return
    print(f"{CELESTE}{NEGRITA} HISTORIAL ({len(historial)} operaciones){RESET}")
    for numero, (nombre, valores, resultado) in enumerate(historial, start=1):
        print(f"{ROSA}  {numero:>2}.{RESET} {nombre}: {valores} = {CELESTE}{resultado}{RESET}")


def limpiar_historial():
    if not historial:
        print(f"{ROSA} El historial ya está vacío.{RESET}")
        return
    respuesta = preguntar(f"¿Borrar las {len(historial)} operaciones guardadas? (s/n): ")
    if respuesta.lower() in ("s", "si", "sí"):
        historial.clear()
        mostrar_resultado("Historial limpiado correctamente.")
    else:
        print(f"{ROSA} Cancelado: el historial se mantiene.{RESET}")


# Menú: sección -> teclas que muestra
MENU = [
    ("BÁSICAS", ["1", "2", "3", "4"]),
    ("AVANZADAS", ["5", "6", "7", "8", "9", "10", "11", "12"]),
    ("HISTORIAL", ["13", "14"]),
]

# Tecla -> (nombre en el menú, función que se ejecuta)
ACCIONES = {
    "1": ("Suma", lambda: operacion_binaria("Suma", "+", operaciones.suma, "Primer número: ", "Segundo número: ")),
    "2": ("Resta", lambda: operacion_binaria("Resta", "-", operaciones.resta, "Primer número: ", "Segundo número: ")),
    "3": ("Multiplicación", lambda: operacion_binaria("Multiplicación", "×", operaciones.multiplicacion, "Primer número: ", "Segundo número: ")),
    "4": ("División", lambda: operacion_binaria("División", "÷", operaciones.division, "Dividendo: ", "Divisor: ")),
    "5": ("Potencia", lambda: operacion_binaria("Potencia", "^", operaciones.potencia, "Base: ", "Exponente: ")),
    "6": ("Módulo (residuo)", lambda: operacion_binaria("Módulo", "mod", operaciones.modulo, "Dividendo: ", "Divisor: ")),
    "7": ("Raíz cuadrada", opcion_raiz_cuadrada),
    "8": ("Porcentaje", opcion_porcentaje),
    "9": ("Valor absoluto", opcion_valor_absoluto),
    "10": ("Factorial", opcion_factorial),
    "11": ("Promedio", opcion_promedio),
    "12": ("Redondeo", opcion_redondeo),
    "13": ("Ver historial", ver_historial),
    "14": ("Limpiar historial", limpiar_historial),
}


# ---------------------------------------------------------------
#  Programa principal
# ---------------------------------------------------------------
def main():
    mostrar_titulo()
    while True:  # repite operaciones hasta que el usuario elija salir
        mostrar_menu()
        opcion = preguntar("Elige una opción: ")
        if opcion == "0":
            break
        if opcion in ACCIONES:
            ACCIONES[opcion][1]()
            pausa()
        else:
            mostrar_error("Opción no válida. Elige un número del menú (0 a 14).")
    print(f"\n{ROSA}{NEGRITA} ░▒▓ ¡Hasta pronto! ▓▒░{RESET}\n")


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        # Ctrl+C o fin de la entrada: salir con elegancia, sin errores feos
        print(f"\n\n{ROSA}{NEGRITA} ░▒▓ Programa finalizado. ¡Hasta pronto! ▓▒░{RESET}\n")
