# 🧮 Parcial 2 — Arquitectura de Software (MapReduce)

## Análisis Nutricional de la Canasta Familiar de Panamá con MapReduce

Este repositorio contiene la solución al examen parcial utilizando el paradigma **MapReduce** para analizar un dataset de **tablas nutricionales de alimentos** de la canasta familiar en Panamá.

---

## 📊 Estructura del Dataset (`data/datos.csv`)

El archivo CSV contiene **96 alimentos** con **11 columnas** separadas por comas:

| Índice | Columna | Unidad |
|--------|---------|--------|
| 0 | Alimentos | — |
| 1 | Calorías | unidades |
| 2 | Proteínas | gramos |
| 3 | **Grasas** | gramos |
| 4 | Calcio | miligramos |
| 5 | **Hierro** | miligramos |
| 6 | **Vitamina A** | unidades internacionales (UI) |
| 7 | **Tiamina (B1)** | miligramos |
| 8 | **Riboflavina (B2)** | miligramos |
| 9 | **Niacina** | miligramos |
| 10 | **Ácido ascórbico (Vitamina C)** | miligramos |

> **Nota:** Algunos valores aparecen como `-` indicando datos no disponibles. Los scripts manejan estos casos automáticamente.



### En Linux / macOS (Bash)

```bash
# Pregunta 1
cat data/datos.csv | python pregunta1/mapper.py | sort | python pregunta1/reducer.py

# Pregunta 2
cat data/datos.csv | python pregunta2/mapper.py | sort | python pregunta2/reducer.py

# Pregunta 3
cat data/datos.csv | python pregunta3/mapper.py | sort | python pregunta3/reducer.py

# Pregunta 4
cat data/datos.csv | python pregunta4/mapper.py | sort | python pregunta4/reducer.py

# Pregunta 5
cat data/datos.csv | python pregunta5/mapper.py | sort | python pregunta5/reducer.py
```

### En Windows (PowerShell)

```powershell
# Pregunta 1
Get-Content data\datos.csv | python pregunta1\mapper.py | sort | python pregunta1\reducer.py

# Pregunta 2
Get-Content data\datos.csv | python pregunta2\mapper.py | sort | python pregunta2\reducer.py

# Pregunta 3
Get-Content data\datos.csv | python pregunta3\mapper.py | sort | python pregunta3\reducer.py

# Pregunta 4
Get-Content data\datos.csv | python pregunta4\mapper.py | sort | python pregunta4\reducer.py

# Pregunta 5
Get-Content data\datos.csv | python pregunta5\mapper.py | sort | python pregunta5\reducer.py
```


## 🔧 Explicación del Patrón MapReduce

```
┌─────────────┐     ┌──────────┐     ┌────────┐     ┌──────────────┐
│  datos.csv  │────▶│  MAPPER  │────▶│  SORT   │────▶│   REDUCER    │
│  (entrada)  │     │ (filtrar │     │(ordenar)│     │ (agregar y   │
│             │     │ y emitir)│     │         │     │  calcular)   │
└─────────────┘     └──────────┘     └────────┘     └──────────────┘
                    key\tvalue        key\tvalue       resultado final
```

1. **Mapper**: Lee cada línea del CSV, extrae las columnas relevantes, aplica filtros si es necesario, y emite pares `clave\tvalor`.
2. **Sort**: Ordena las salidas del mapper por clave (simulado con `sort` en terminal).
3. **Reducer**: Agrega los valores por clave y produce el resultado final.

---

## 📋 Requisitos

- **Python 3.6+** (no requiere librerías externas, solo la librería estándar)
- El archivo `datos.csv` debe estar en la carpeta `data/` del proyecto

---

## 👤 Autor

Juan Manuel Arango Bedoya
Solución desarrollada para el Parcial 2 de Arquitectura de Software.
