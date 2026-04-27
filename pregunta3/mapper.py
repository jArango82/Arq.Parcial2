#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
=========================================================================
PREGUNTA 3: ¿Cuántos alimentos tienen más de 0.1 gramos de tiamina?
=========================================================================
MAPPER: Lee cada línea del CSV y emite una clave fija "CONTEO" con
        valor 1 si el alimento tiene más de 0.1 g de tiamina.
        También emite el nombre del alimento para referencia.

Estructura del CSV (separado por comas):
  Índice 0:  Alimentos
  Índice 1:  Calorías (unidades)
  Índice 2:  Proteínas (gramos)
  Índice 3:  Grasas (gramos)
  Índice 4:  Calcio (miligramos)
  Índice 5:  Hierro (miligramos)
  Índice 6:  Vitamina A (UI)
  Índice 7:  Tiamina / B1 (miligramos)           <-- COLUMNA DE INTERÉS
  Índice 8:  Riboflavina / B2 (miligramos)
  Índice 9:  Niacina (miligramos)
  Índice 10: Ácido ascórbico / Vitamina C (miligramos)

Lógica del filtro:
  Solo se emiten los alimentos donde tiamina > 0.1

Salida del mapper (stdout):
  CONTEO\talimento     (una línea por cada alimento que cumple)

Ejecución local (simulando Hadoop Streaming):
  cat datos.csv | python mapper.py | sort | python reducer.py
=========================================================================
"""

import sys
import csv

# Índices de las columnas relevantes
COL_ALIMENTO = 0
COL_TIAMINA = 7

# Umbral definido por la pregunta
UMBRAL_TIAMINA = 0.1

# Leer línea por línea desde la entrada estándar (stdin)
reader = csv.reader(sys.stdin)

for linea in reader:
    # Saltar líneas vacías o con menos columnas de las esperadas
    if len(linea) < 11:
        continue

    alimento = linea[COL_ALIMENTO].strip()
    tiamina_str = linea[COL_TIAMINA].strip()

    # Saltar la fila de encabezado
    if alimento.lower() == "alimentos":
        continue

    # Manejar valores no disponibles ("-" o vacíos)
    if tiamina_str == "-" or tiamina_str == "":
        continue

    try:
        tiamina = float(tiamina_str)
    except ValueError:
        continue

    # Solo emitir si la tiamina es mayor a 0.1 gramos
    if tiamina > UMBRAL_TIAMINA:
        # Usamos clave fija "CONTEO" para que el reducer pueda sumar
        # También pasamos el nombre del alimento como referencia
        print(f"CONTEO\t{alimento}")
