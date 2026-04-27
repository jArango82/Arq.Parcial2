#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
=========================================================================
PREGUNTA 4: ¿Cuál es el alimento que posee mayor suma de vitaminas?
=========================================================================
REDUCER: Recibe pares (alimento, suma_vitaminas) del mapper y determina
         cuál alimento tiene la mayor suma total de vitaminas.

Entrada (stdin, ordenada):
  alimento\tsuma_vitaminas

Salida (stdout):
  El alimento con mayor suma de vitaminas y su valor.

Ejecución local (simulando Hadoop Streaming):
  cat datos.csv | python mapper.py | sort | python reducer.py
=========================================================================
"""

import sys

# Variables para rastrear el máximo
max_alimento = None
max_suma = float('-inf')

for linea in sys.stdin:
    linea = linea.strip()
    if not linea:
        continue

    partes = linea.split('\t')
    if len(partes) != 2:
        continue

    alimento = partes[0]

    try:
        suma = float(partes[1])
    except ValueError:
        continue

    # Comparar con el máximo actual
    if suma > max_suma:
        max_suma = suma
        max_alimento = alimento

# Emitir el resultado final
if max_alimento is not None:
    print(f"=== RESULTADO PREGUNTA 4 ===")
    print(f"El alimento con mayor suma de vitaminas es:")
    print(f"  Alimento:         {max_alimento}")
    print(f"  Suma vitaminas:   {max_suma}")
    print(f"  (Vitamina A [UI] + Tiamina [mg] + Riboflavina [mg] + Niacina [mg] + Vitamina C [mg])")
else:
    print("No se encontraron datos válidos.")
