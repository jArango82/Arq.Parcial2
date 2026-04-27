#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
=========================================================================
PREGUNTA 2: ¿Cuál es el alimento con mayor cantidad de vitamina C?
=========================================================================
REDUCER: Recibe pares (alimento, vitamina_c) del mapper y determina
         cuál alimento tiene la mayor cantidad de vitamina C.

Entrada (stdin, ordenada):
  alimento\tvitamina_c

Salida (stdout):
  El alimento con mayor cantidad de vitamina C y su valor.

Ejecución local (simulando Hadoop Streaming):
  cat datos.csv | python mapper.py | sort | python reducer.py
=========================================================================
"""

import sys

# Variables para rastrear el máximo
max_alimento = None
max_vitamina_c = float('-inf')

for linea in sys.stdin:
    linea = linea.strip()
    if not linea:
        continue

    partes = linea.split('\t')
    if len(partes) != 2:
        continue

    alimento = partes[0]

    try:
        vitamina_c = float(partes[1])
    except ValueError:
        continue

    # Comparar con el máximo actual
    if vitamina_c > max_vitamina_c:
        max_vitamina_c = vitamina_c
        max_alimento = alimento

# Emitir el resultado final
if max_alimento is not None:
    print(f"=== RESULTADO PREGUNTA 2 ===")
    print(f"El alimento con mayor cantidad de vitamina C es:")
    print(f"  Alimento:    {max_alimento}")
    print(f"  Vitamina C:  {max_vitamina_c} miligramos")
else:
    print("No se encontraron datos válidos.")
