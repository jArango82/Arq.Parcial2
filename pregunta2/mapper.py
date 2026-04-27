#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
=========================================================================
PREGUNTA 2: ¿Cuál es el alimento con mayor cantidad de vitamina C?
=========================================================================
MAPPER: Lee cada línea del CSV y emite el nombre del alimento junto
        con su cantidad de vitamina C (ácido ascórbico).

Estructura del CSV (separado por comas):
  Índice 0:  Alimentos
  Índice 1:  Calorías (unidades)
  Índice 2:  Proteínas (gramos)
  Índice 3:  Grasas (gramos)
  Índice 4:  Calcio (miligramos)
  Índice 5:  Hierro (miligramos)
  Índice 6:  Vitamina A (UI)
  Índice 7:  Tiamina / B1 (miligramos)
  Índice 8:  Riboflavina / B2 (miligramos)
  Índice 9:  Niacina (miligramos)
  Índice 10: Ácido ascórbico / Vitamina C (miligramos)  <-- COLUMNA DE INTERÉS

Salida del mapper (stdout):
  alimento\tvitamina_c

Ejecución local (simulando Hadoop Streaming):
  cat datos.csv | python mapper.py | sort | python reducer.py
=========================================================================
"""

import sys
import csv

# Índices de las columnas relevantes
COL_ALIMENTO = 0
COL_VITAMINA_C = 10

# Leer línea por línea desde la entrada estándar (stdin)
reader = csv.reader(sys.stdin)

for linea in reader:
    # Saltar líneas vacías o con menos columnas de las esperadas
    if len(linea) < 11:
        continue

    alimento = linea[COL_ALIMENTO].strip()
    vitamina_c_str = linea[COL_VITAMINA_C].strip()

    # Saltar la fila de encabezado
    if alimento.lower() == "alimentos":
        continue

    # Manejar valores no disponibles ("-" o vacíos)
    if vitamina_c_str == "-" or vitamina_c_str == "":
        continue

    try:
        vitamina_c = float(vitamina_c_str)
    except ValueError:
        continue

    # Emitir: alimento <TAB> vitamina_c
    print(f"{alimento}\t{vitamina_c}")
