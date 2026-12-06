"""
Problema 5 - Control de horas trabajadas por semana
Fundamentos de Programación (213022) - UNAD - Fase 5 Evaluación Final POA
Autor: Gamaliel Alejandro Ruiz Matallana

Una matriz registra las horas que trabaja cada recurso (persona) de lunes
a viernes con el formato:
    [Nombre del recurso, Lunes, Martes, Miércoles, Jueves, Viernes]

El programa calcula el total de horas semanales de cada recurso y clasifica
su jornada:
    - Más de 40 horas  -> "Sobretiempo"
    - 40 horas o menos -> "Horario estándar"
"""

# ---------------------------------------------------------------
# Constantes
# ---------------------------------------------------------------
UMBRAL_HORAS = 40          # límite de horas semanales
MAX_HORAS_DIA = 24         # un día no puede tener más de 24 horas
DIAS = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes"]


# ---------------------------------------------------------------
# Datos iniciales: matriz de 4 recursos
# ---------------------------------------------------------------
def crear_matriz_horas():
    """Crea la matriz con las horas trabajadas por 4 recursos.

    Cada fila tiene el formato:
        [Nombre, Lunes, Martes, Miércoles, Jueves, Viernes]

    Retorna:
        list: matriz de 4 filas x 6 columnas.
    """
    return [
        ["Ana Torres",   8,  8,   8,  8,  8],   # 40.0 h (justo en el límite)
        ["Carlos Pérez", 9, 10, 9.5,  8,  9],   # 45.5 h
        ["Luisa Gómez",  7,  8,   6,  8,  7],   # 36.0 h
        ["Jorge Díaz",  10,  9,  11,  8, 10],   # 48.0 h
    ]


# ---------------------------------------------------------------
# Funciones de cálculo (lógica de negocio)
# ---------------------------------------------------------------
def calcular_total_horas(fila):
    """Suma las horas de lunes a viernes de un recurso.

    Recorre con un ciclo for las columnas 1 a 5 de la fila
    (la columna 0 es el nombre, por eso no se suma).

    Parámetros:
        fila (list): [Nombre, Lunes, Martes, Miércoles, Jueves, Viernes]

    Retorna:
        float: total de horas trabajadas en la semana.
    """
    total = 0
    for columna in range(1, len(DIAS) + 1):
        total = total + fila[columna]
    return total


def clasificar_jornada(total_horas):
    """Clasifica la jornada según el total de horas semanales.

    Parámetros:
        total_horas (float): horas trabajadas en la semana.

    Retorna:
        str: "Sobretiempo" si supera 40 horas; si no, "Horario estándar".
    """
    if total_horas > UMBRAL_HORAS:
        return "Sobretiempo"
    else:
        return "Horario estándar"


def procesar_recurso(fila):
    """Calcula el total semanal de un recurso y clasifica su jornada.

    Es la función principal que pide el problema: une el cálculo de la
    suma y la clasificación en un solo paso.

    Parámetros:
        fila (list): [Nombre, Lunes, Martes, Miércoles, Jueves, Viernes]

    Retorna:
        tuple: (total_horas, clasificacion)
    """
    total = calcular_total_horas(fila)
    clasificacion = clasificar_jornada(total)
    return total, clasificacion


# ---------------------------------------------------------------
# Procedimientos de salida
# ---------------------------------------------------------------
def formato_horas(valor):
    """Muestra las horas con un decimal: 45.5 -> '45.5', 40 -> '40.0'."""
    return f"{valor:.1f}"


def mostrar_informe(matriz):
    """Imprime el informe semanal: nombre, horas por día, total y jornada.

    Al final muestra un resumen del equipo.

    Parámetros:
        matriz (list): matriz de horas de los recursos.
    """
    print("\n" + "=" * 86)
    print(" INFORME SEMANAL DE HORAS TRABAJADAS".center(86))
    print("=" * 86)

    # Encabezado
    print(f"{'Recurso':<14}", end="")
    for dia in DIAS:
        print(f"{dia[:3]:>6}", end="")
    print(f"{'Total':>8}   {'Clasificación'}")
    print("-" * 86)

    total_equipo = 0
    cantidad_sobretiempo = 0

    # Una fila del informe por cada recurso de la matriz
    for fila in matriz:
        total, clasificacion = procesar_recurso(fila)
        total_equipo = total_equipo + total
        if clasificacion == "Sobretiempo":
            cantidad_sobretiempo = cantidad_sobretiempo + 1

        print(f"{fila[0]:<14}", end="")
        for columna in range(1, len(DIAS) + 1):
            print(f"{formato_horas(fila[columna]):>6}", end="")
        print(f"{formato_horas(total):>8}   {clasificacion}")

    print("-" * 86)
    print(f"Total de horas del equipo: {formato_horas(total_equipo)}")
    print(f"Recursos en sobretiempo: {cantidad_sobretiempo} de {len(matriz)}")
    print(f"Recursos en horario estándar: {len(matriz) - cantidad_sobretiempo} de {len(matriz)}")
    print(f"(Umbral: más de {UMBRAL_HORAS} horas semanales = Sobretiempo)")


def mostrar_menu():
    """Imprime el menú principal."""
    print("\n==============================")
    print("   Control de Horas Semanales")
    print("==============================")
    print("1. Ver informe semanal.")
    print("2. Actualizar las horas de un recurso.")
    print("3. Salir.")


# ---------------------------------------------------------------
# Lectura y validación de datos
# ---------------------------------------------------------------
def es_numero_valido(texto):
    """Indica si un texto es un número positivo, entero o con decimales.

    Acepta '8', '9.5' o '7,5' (coma o punto decimal). No usa try/except:
    revisa que, al quitar un solo separador decimal, queden solo dígitos.

    Parámetros:
        texto (str): dato digitado por el usuario.

    Retorna:
        bool: True si es un número válido, False si no.
    """
    texto = texto.replace(",", ".", 1)
    return texto.replace(".", "", 1).isdecimal()


def leer_horas(dia):
    """Pide las horas de un día y repite hasta que el dato sea válido (0 a 24).

    Parámetros:
        dia (str): nombre del día que se está registrando.

    Retorna:
        float: horas trabajadas ese día.
    """
    while True:
        texto = input(f"  Horas del {dia}: ").strip()
        if es_numero_valido(texto):
            horas = float(texto.replace(",", ".", 1))
            if horas <= MAX_HORAS_DIA:
                return horas
            print(f"  Dato no válido: un día no puede tener más de {MAX_HORAS_DIA} horas.")
        else:
            print("  Dato no válido: escriba un número, por ejemplo 8 o 7.5.")


def leer_opcion(mensaje, minimo, maximo):
    """Pide un número entero entre minimo y maximo y repite hasta que sea válido.

    Retorna:
        int: opción elegida por el usuario.
    """
    while True:
        texto = input(mensaje).strip()
        if texto.isdecimal() and minimo <= int(texto) <= maximo:
            return int(texto)
        print(f"Dato no válido: escriba un número del {minimo} al {maximo}.")


def actualizar_recurso(matriz):
    """Permite elegir un recurso y volver a registrar sus horas de la semana.

    Parámetros:
        matriz (list): matriz de horas (se modifica directamente).
    """
    print("\nRecursos registrados:")
    for numero in range(len(matriz)):
        print(f"  {numero + 1}. {matriz[numero][0]}")

    elegido = leer_opcion(f"Elija el recurso (1-{len(matriz)}): ", 1, len(matriz))
    fila = matriz[elegido - 1]
    print(f"\nRegistrando las horas de {fila[0]}:")

    for columna in range(1, len(DIAS) + 1):
        fila[columna] = leer_horas(DIAS[columna - 1])

    total, clasificacion = procesar_recurso(fila)
    print(f"\nHoras actualizadas. {fila[0]}: {formato_horas(total)} horas -> {clasificacion}")


# ---------------------------------------------------------------
# Programa principal
# ---------------------------------------------------------------
def main():
    """Controla el menú hasta que el usuario elija salir."""
    matriz_horas = crear_matriz_horas()
    opcion = 0

    while opcion != 3:
        mostrar_menu()
        opcion = leer_opcion("¿Cuál es su opción? ", 1, 3)

        if opcion == 1:
            mostrar_informe(matriz_horas)
        elif opcion == 2:
            actualizar_recurso(matriz_horas)
        else:
            print("\nPrograma finalizado. ¡Gracias por usar el sistema!")


if __name__ == "__main__":
    main()
