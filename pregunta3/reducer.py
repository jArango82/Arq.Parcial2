#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
=========================================================================
PREGUNTA 3: ¿Cuántos alimentos tienen más de 0.1 gramos de tiamina?
=========================================================================
REDUCER: Recibe las líneas emitidas por el mapper (solo alimentos con
         tiamina > 0.1) y cuenta cuántos son en total.

Entrada (stdin, ordenada):
  CONTEO\talimento

Salida (stdout):
  Cantidad total de alimentos que cumplen la condición y la lista
  de dichos alimentos.

Ejecución local (simulando Hadoop Streaming):
  cat datos.csv | python mapper.py | sort | python reducer.py
=========================================================================
"""

import sys

# Contador y lista de alimentos que cumplen
conteo = 0
alimentos_lista = []

for linea in sys.stdin:
    linea = linea.strip()
    if not linea:
        continue

    partes = linea.split('\t')
    if len(partes) != 2:
        continue

    # partes[0] es "CONTEO", partes[1] es el nombre del alimento
    alimento = partes[1]
    conteo += 1
    alimentos_lista.append(alimento)

# Emitir el resultado final
print(f"=== RESULTADO PREGUNTA 3 ===")
print(f"Cantidad de alimentos con más de 0.1 gramos de tiamina: {conteo}")
print(f"\nLista de alimentos que cumplen la condición:")
for i, alimento in enumerate(alimentos_lista, 1):
    print(f"  {i}. {alimento}")
