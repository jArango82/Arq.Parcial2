#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
=========================================================================
PREGUNTA 5: ¿Cuáles alimentos aportan más de 1 mg de hierro
            y menos de 3 g de grasas?
=========================================================================
MAPPER: Lee cada línea del CSV y emite el alimento si cumple AMBAS
        condiciones simultáneamente:
          - Hierro > 1 mg   (columna índice 5)
          - Grasas < 3 g    (columna índice 3)

Estructura del CSV (separado por comas):
  Índice 0:  Alimentos
  Índice 1:  Calorías (unidades)
  Índice 2:  Proteínas (gramos)
  Índice 3:  Grasas (gramos)              <-- CONDICIÓN: < 3
  Índice 4:  Calcio (miligramos)
  Índice 5:  Hierro (miligramos)          <-- CONDICIÓN: > 1
  Índice 6:  Vitamina A (UI)
  Índice 7:  Tiamina / B1 (miligramos)
  Índice 8:  Riboflavina / B2 (miligramos)
  Índice 9:  Niacina (miligramos)
  Índice 10: Ácido ascórbico / Vitamina C (miligramos)

Salida del mapper (stdout):
  FILTRO\talimento\thierro\tgrasas

Ejecución local (simulando Hadoop Streaming):
  cat datos.csv | python mapper.py | sort | python reducer.py
=========================================================================
"""

import sys
import csv

# Índices de las columnas relevantes
COL_ALIMENTO = 0
COL_GRASAS = 3
COL_HIERRO = 5

# Umbrales definidos por la pregunta
UMBRAL_HIERRO = 1.0    # más de 1 mg
UMBRAL_GRASAS = 3.0    # menos de 3 g

# Leer línea por línea desde la entrada estándar (stdin)
reader = csv.reader(sys.stdin)

for linea in reader:
    # Saltar líneas vacías o con menos columnas de las esperadas
    if len(linea) < 11:
        continue

    alimento = linea[COL_ALIMENTO].strip()
    grasas_str = linea[COL_GRASAS].strip()
    hierro_str = linea[COL_HIERRO].strip()

    # Saltar la fila de encabezado
    if alimento.lower() == "alimentos":
        continue

    # Manejar valores no disponibles ("-" o vacíos)
    if grasas_str == "-" or grasas_str == "" or hierro_str == "-" or hierro_str == "":
        continue

    try:
        grasas = float(grasas_str)
        hierro = float(hierro_str)
    except ValueError:
        continue

    # Verificar AMBAS condiciones: hierro > 1 mg  AND  grasas < 3 g
    if hierro > UMBRAL_HIERRO and grasas < UMBRAL_GRASAS:
        # Emitir: FILTRO <TAB> alimento <TAB> hierro <TAB> grasas
        print(f"FILTRO\t{alimento}\t{hierro}\t{grasas}")
