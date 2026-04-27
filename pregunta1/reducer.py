#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
=========================================================================
PREGUNTA 1: ¿Cuál es el alimento con mayor cantidad de grasas?
=========================================================================
REDUCER: Recibe pares (alimento, grasas) del mapper (ya ordenados por
         sort) y determina cuál alimento tiene la mayor cantidad de grasas.
=========================================================================
"""

import sys

# Variables para rastrear el máximo
max_alimento = None
max_grasas = float('-inf')  # Inicializar con el menor valor posible

for linea in sys.stdin:
    linea = linea.strip()
    if not linea:
        continue

    # Separar por tabulación
    partes = linea.split('\t')
    if len(partes) != 2:
        continue

    alimento = partes[0]

    try:
        grasas = float(partes[1])
    except ValueError:
        continue

    # Comparar con el máximo actual
    if grasas > max_grasas:
        max_grasas = grasas
        max_alimento = alimento

# Emitir el resultado final
if max_alimento is not None:
    print(f"=== RESULTADO PREGUNTA 1 ===")
    print(f"El alimento con mayor cantidad de grasas es:")
    print(f"  Alimento: {max_alimento}")
    print(f"  Grasas:   {max_grasas} gramos")
else:
    print("No se encontraron datos válidos.")
