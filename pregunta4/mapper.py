#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
=========================================================================
PREGUNTA 4: ¿Cuál es el alimento que posee mayor suma de vitaminas?
=========================================================================
MAPPER: Lee cada línea del CSV y calcula la SUMA de todas las vitaminas
        disponibles para cada alimento, luego emite el alimento y su
        suma total de vitaminas.

Vitaminas consideradas en el dataset:
  - Vitamina A (índice 6)        - en unidades internacionales (UI)
  - Tiamina / B1 (índice 7)      - en miligramos
  - Riboflavina / B2 (índice 8)  - en miligramos
  - Niacina (índice 9)           - en miligramos
  - Vitamina C (índice 10)       - en miligramos

NOTA IMPORTANTE: Las unidades son diferentes (UI vs mg). Se suman los
valores numéricos tal como aparecen en el dataset, siguiendo la
interpretación literal de la pregunta del examen.

Salida del mapper (stdout):
  alimento\tsuma_vitaminas

Ejecución local (simulando Hadoop Streaming):
  cat datos.csv | python mapper.py | sort | python reducer.py
=========================================================================
"""

import sys
import csv

# Índices de las columnas de vitaminas
COL_ALIMENTO = 0
COL_VITAMINA_A = 6       # Vitamina A (UI)
COL_TIAMINA = 7          # Tiamina / B1 (mg)
COL_RIBOFLAVINA = 8      # Riboflavina / B2 (mg)
COL_NIACINA = 9          # Niacina (mg)
COL_VITAMINA_C = 10      # Vitamina C / Ácido ascórbico (mg)

# Lista de índices de todas las columnas de vitaminas
COLS_VITAMINAS = [COL_VITAMINA_A, COL_TIAMINA, COL_RIBOFLAVINA, COL_NIACINA, COL_VITAMINA_C]

# Leer línea por línea desde la entrada estándar (stdin)
reader = csv.reader(sys.stdin)

for linea in reader:
    # Saltar líneas vacías o con menos columnas de las esperadas
    if len(linea) < 11:
        continue

    alimento = linea[COL_ALIMENTO].strip()

    # Saltar la fila de encabezado
    if alimento.lower() == "alimentos":
        continue

    # Calcular la suma de todas las vitaminas
    suma_vitaminas = 0.0
    datos_validos = True

    for col in COLS_VITAMINAS:
        valor_str = linea[col].strip()

        # Manejar valores no disponibles ("-" o vacíos)
        if valor_str == "-" or valor_str == "":
            # Si falta algún dato de vitamina, se trata como 0
            continue

        try:
            valor = float(valor_str)
            suma_vitaminas += valor
        except ValueError:
            continue

    # Emitir: alimento <TAB> suma_vitaminas
    print(f"{alimento}\t{suma_vitaminas}")
