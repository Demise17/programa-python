# Control de horas trabajadas por semana – Problema 5

Solución de la **Fase 5 – Evaluación Final POA** del curso **Fundamentos de Programación (213022)** de la UNAD.

**Autor:** Gamaliel Alejandro Ruiz Matallana · **Grupo:** 213022_497

## Descripción

Una matriz registra las horas que trabaja cada recurso (persona) de un equipo de lunes a viernes con el formato:

```
[Nombre del recurso, Lunes, Martes, Miércoles, Jueves, Viernes]
```

El programa calcula el total de horas semanales de cada recurso y clasifica su jornada:

| Total semanal   | Clasificación      |
|-----------------|--------------------|
| Más de 40 horas | Sobretiempo        |
| 40 horas o menos| Horario estándar   |

## Cómo ejecutarlo

Necesitas Python 3 instalado.

```bash
python Problema_05_GamalielRuiz.py
```

Menú del programa:

1. Ver informe semanal.
2. Actualizar las horas de un recurso.
3. Salir.

## Ejemplo de salida

```
Recurso          Lun   Mar   Mié   Jue   Vie   Total   Clasificación
--------------------------------------------------------------------------
Ana Torres       8.0   8.0   8.0   8.0   8.0    40.0   Horario estándar
Carlos Pérez     9.0  10.0   9.5   8.0   9.0    45.5   Sobretiempo
Luisa Gómez      7.0   8.0   6.0   8.0   7.0    36.0   Horario estándar
Jorge Díaz      10.0   9.0  11.0   8.0  10.0    48.0   Sobretiempo
```

## Funciones principales

| Función | Qué hace |
|---|---|
| `crear_matriz_horas()` | Crea la matriz con los 4 recursos. |
| `calcular_total_horas(fila)` | Suma las horas de lunes a viernes con un ciclo `for`. |
| `clasificar_jornada(total)` | Devuelve "Sobretiempo" o "Horario estándar". |
| `procesar_recurso(fila)` | Calcula el total y la clasificación de un recurso. |
| `mostrar_informe(matriz)` | Imprime el informe y el resumen del equipo. |
| `actualizar_recurso(matriz)` | Permite registrar de nuevo las horas de un recurso, validando cada dato (0 a 24). |

## Conceptos aplicados

Matrices (arreglos bidimensionales), estructuras de control (`if / elif / else`), estructuras repetitivas (`for`, `while`), funciones con parámetros y retorno, constantes y validación de datos.
