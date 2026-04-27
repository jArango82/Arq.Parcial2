#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
=========================================================================
PREGUNTA 5: ¿Cuáles alimentos aportan más de 1 mg de hierro
            y menos de 3 g de grasas?
=========================================================================
REDUCER: Recibe los alimentos filtrados por el mapper (que ya cumplen
         ambas condiciones) y genera la lista final.

Entrada (stdin, ordenada):
  FILTRO\talimento\thierro\tgrasas

Salida (stdout):
  Lista de alimentos que cumplen ambas condiciones con sus valores.

Ejecución local (simulando Hadoop Streaming):
  cat datos.csv | python mapper.py | sort | python reducer.py
=========================================================================
"""

import sys

# Lista para almacenar los alimentos que cumplen
alimentos_filtrados = []

for linea in sys.stdin:
    linea = linea.strip()
    if not linea:
        continue

    partes = linea.split('\t')
    if len(partes) != 4:
        continue

    # partes[0] = "FILTRO", partes[1] = alimento, partes[2] = hierro, partes[3] = grasas
    alimento = partes[1]

    try:
        hierro = float(partes[2])
        grasas = float(partes[3])
    except ValueError:
        continue

    alimentos_filtrados.append((alimento, hierro, grasas))

# Emitir el resultado final
print(f"=== RESULTADO PREGUNTA 5 ===")
print(f"Alimentos con más de 1 mg de hierro y menos de 3 g de grasas:")
print(f"Total encontrados: {len(alimentos_filtrados)}")
print(f"")
print(f"{'#':<4} {'Alimento':<35} {'Hierro (mg)':<15} {'Grasas (g)':<12}")
print(f"{'-'*4} {'-'*35} {'-'*15} {'-'*12}")

for i, (alimento, hierro, grasas) in enumerate(alimentos_filtrados, 1):
    print(f"{i:<4} {alimento:<35} {hierro:<15} {grasas:<12}")
