#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
=========================================================================
PREGUNTA 1: ¿Cuál es el alimento con mayor cantidad de grasas?
=========================================================================
MAPPER: Lee cada línea del CSV y emite el nombre del alimento junto
        con su cantidad de grasas.
=========================================================================
"""

import sys
import csv

# Índice de la columna de Grasas en el CSV
COL_ALIMENTO = 0
COL_GRASAS = 3

# Leer línea por línea desde la entrada estándar (stdin)
reader = csv.reader(sys.stdin)

for linea in reader:
    # Saltar líneas vacías o con menos columnas de las esperadas
    if len(linea) < 11:
        continue

    alimento = linea[COL_ALIMENTO].strip()
    grasas_str = linea[COL_GRASAS].strip()

    # Saltar la fila de encabezado
    if alimento.lower() == "alimentos":
        continue

    # Manejar valores no disponibles ("-" o vacíos)
    if grasas_str == "-" or grasas_str == "":
        continue

    try:
        grasas = float(grasas_str)
    except ValueError:
        # Si no se puede convertir a número, saltar la línea
        continue

    # Emitir: alimento <TAB> grasas
    print(f"{alimento}\t{grasas}")
