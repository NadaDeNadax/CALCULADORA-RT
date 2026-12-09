<p align="center">
  <img src="banner.svg" alt="CALCULADORA RT" width="100%">
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.8%2B-ff5fd2?style=for-the-badge&logo=python&logoColor=00e5ff&labelColor=000000" alt="Python">
  <img src="https://img.shields.io/badge/Git-control%20de%20versiones-00e5ff?style=for-the-badge&logo=git&logoColor=ff5fd2&labelColor=000000" alt="Git">
  <img src="https://img.shields.io/badge/GitHub-Issues-ff5fd2?style=for-the-badge&logo=github&logoColor=00e5ff&labelColor=000000" alt="GitHub">
  <img src="https://img.shields.io/badge/Markdown-docs-00e5ff?style=for-the-badge&logo=markdown&logoColor=ff5fd2&labelColor=000000" alt="Markdown">
</p>

<p align="center"><b>░▒▓ Práctica 2 · SIS2420B · Ampliación de la calculadora ▓▒░</b></p>

# 💗 CALCULADORA RT 🩵

## 📖 Descripción general
**CALCULADORA RT** es una calculadora de consola hecha en Python. Muestra un menú de colores (rosa, negro y celeste con efecto *glitch*), pide los datos, valida que sean correctos y muestra el resultado. Puedes hacer todas las operaciones que quieras sin reiniciar el programa y consultar un historial de lo que calculaste.

## 🎯 Objetivo
Ampliar la calculadora de las clases anteriores con nuevas operaciones matemáticas, validaciones y un menú claro, usando **GitHub Issues** para organizar las tareas, **Git** para registrar los cambios y **Markdown** para documentar el proyecto.

## 📊 Tabla de operaciones y estados
| N.º | Funcionalidad | Tipo | Estado |
|:---:|---|---|---|
| 1 | Potencia | Obligatoria | ✅ Completada y probada |
| 2 | Módulo | Obligatoria | ✅ Completada y probada |
| 3 | Raíz cuadrada | Obligatoria | ✅ Completada y probada |
| 4 | Porcentaje | Obligatoria | ✅ Completada y probada |
| 5 | Valor absoluto | Obligatoria | ✅ Completada y probada |
| 6 | Factorial | Obligatoria | ✅ Completada y probada |
| 7 | Promedio | Obligatoria | ✅ Completada y probada |
| 8 | Redondeo | Obligatoria | ✅ Completada y probada |
| 9 | Validación de entradas | Obligatoria | ✅ Completada y probada |
| 10 | División por cero | Obligatoria | ✅ Completada y probada |
| 11 | Mejorar el menú | Obligatoria | ✅ Completada y probada |
| 12 | Repetir operaciones | Obligatoria | ✅ Completada y probada |
| 13 | Historial de operaciones | Adicional | ✅ Completada y probada |
| 14 | Limpiar historial | Adicional | ✅ Completada y probada |
| 15 | Mejorar documentación | Adicional | ✅ Completada y probada |

> Además, el menú incluye las operaciones básicas **suma, resta, multiplicación y división** como base de la calculadora.

## ✨ Descripción de las funcionalidades
| Funcionalidad | Qué hace |
|---|---|
| **Potencia** | Calcula una base elevada a un exponente positivo, negativo o cero. Rechaza 0⁰ (indeterminado), 0 con exponente negativo y base negativa con exponente decimal. |
| **Módulo** | Devuelve el residuo de una división. No permite divisor cero. |
| **Raíz cuadrada** | Calcula la raíz de un número. Rechaza negativos con un mensaje claro. |
| **Porcentaje** | Calcula un porcentaje de una cantidad (15 % de 200 = 30). |
| **Valor absoluto** | Devuelve el número sin signo. |
| **Factorial** | Calcula n! para enteros no negativos. Rechaza negativos y decimales (máximo 1000). |
| **Promedio** | Promedia una cantidad variable de números (se termina con Enter vacío). Sin números muestra un error. |
| **Redondeo** | Redondea a los decimales indicados (de 0 a 15). Con Enter puedes redondear el último resultado. |
| **Validación de entradas** | Si escribes texto, vacío, `nan` o `inf`, muestra un error y vuelve a pedir el dato. Acepta `3.5` y `3,5`. |
| **División por cero** | Evita dividir y calcular módulo con divisor cero e informa al usuario. |
| **Menú mejorado** | Menú organizado en secciones: básicas, avanzadas e historial. |
| **Repetir operaciones** | Después de cada cálculo vuelve al menú; se sale con la opción `0`. |
| **Historial** | Guarda nombre, valores y resultado de cada operación válida mientras el programa está abierto. |
| **Limpiar historial** | Borra el historial (con confirmación) y avisa que quedó limpio. |
| **Documentación** | Este README, con ejemplos y estados reales. |

## 🧰 Tecnologías
- 🐍 **Python 3** (solo la biblioteca estándar: `math`, `decimal`, `random`, `os`)
- 🌿 **Git** para el control de versiones
- 🐙 **GitHub** y **GitHub Issues** para organizar las tareas
- 📝 **Markdown** para la documentación

## 📋 Requisitos
- Python 3.8 o superior (probado con Python 3.12).
- Git (solo para clonar el repositorio).
- Una terminal que soporte colores: Windows Terminal, PowerShell, VS Code, macOS Terminal o Linux.
- No hay que instalar librerías externas.

## ⚙️ Instalación y ejecución
### 📥 Clonar el repositorio
```bash
git clone https://github.com/NadaDeNadax/CALCULADORA-RT.git
cd CALCULADORA-RT
```

### ▶️ Ejecutar la calculadora
```bash
python calculadora.py
```
En Windows también puedes usar `py calculadora.py`. En macOS o Linux, `python3 calculadora.py`.

## 💻 Ejemplos de uso
Los siguientes ejemplos son resultados reales de la ejecución (sin colores).

**Menú principal**
```
 ▓▒░ CALCULADORA RT ░▒▓
  Práctica 2 - SIS2420B

════════════════════════════════════════
   MENÚ PRINCIPAL
════════════════════════════════════════
 ░▒ BÁSICAS
   [ 1] Suma
   [ 2] Resta
   [ 3] Multiplicación
   [ 4] División
 ░▒ AVANZADAS
   [ 5] Potencia
   [ 6] Módulo (residuo)
   [ 7] Raíz cuadrada
   [ 8] Porcentaje
   [ 9] Valor absoluto
   [10] Factorial
   [11] Promedio
   [12] Redondeo
 ░▒ HISTORIAL
   [13] Ver historial
   [14] Limpiar historial
 ░▒ SALIR
   [ 0] Salir
════════════════════════════════════════
```

**Porcentaje (15 % de 200)**
```
Elige una opción: 8
Porcentaje (ejemplo: 15): 15
Cantidad (ejemplo: 200): 200
 ✔ Resultado: 30
```

**Potencia con exponente negativo**
```
Elige una opción: 5
Base: 2
Exponente: -2
 ✔ Resultado: 0.25
```

**Promedio de varios números**
```
Elige una opción: 11
Escribe los números uno por uno. Enter vacío para terminar.
Número 1: 2
Número 2: 4
Número 3: 6
Número 4:
 ✔ Resultado: 4
```

**Errores controlados**
```
Elige una opción: 4
Dividendo: 5
Divisor: 0
 ✖ ERROR  No se puede dividir entre cero.

Elige una opción: 7
Número: -4
 ✖ ERROR  No existe la raíz cuadrada real de un número negativo.

Elige una opción: 10
Número entero no negativo: 3.5
 ✖ ERROR  El factorial solo se calcula para números enteros (sin decimales).

Elige una opción: 1
Primer número: abc
 ✖ ERROR  Entrada no válida: escribe un número (ejemplo: 12 o 3.5).
Primer número:
```

**Redondeo y historial**
```
Elige una opción: 12
Número a redondear (Enter = último resultado 3.33333333333):
Cantidad de decimales: 2
 ✔ Resultado: 3.33

Elige una opción: 13
 HISTORIAL (2 operaciones)
   1. División: 10 ÷ 3 = 3.33333333333
   2. Redondeo: 3.33333333333 a 2 decimales = 3.33

Elige una opción: 14
¿Borrar las 2 operaciones guardadas? (s/n): s
 ✔ Resultado: Historial limpiado correctamente.
```

## 🗂️ Estructura de archivos
```
CALCULADORA-RT/
├── README.md          # Documentación del proyecto
├── banner.svg         # Imagen decorativa del README
├── .gitignore         # Ignora archivos temporales de Python
├── calculadora.py     # Menú, entrada de datos, resultados e historial
└── operaciones.py     # Funciones matemáticas y sus validaciones
```
Se usan solo **2 archivos Python** (`calculadora.py` y `operaciones.py`).

## 👩‍💻 Autor

**Tracy Venecia Rojas Portugal**
Docente: Ing. Saúl Serrudo Condori · Auxiliar: Fernando Morales Flores
GitHub: [@NadaDeNadax](https://github.com/NadaDeNadax)
