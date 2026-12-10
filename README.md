# Análisis de datos del menú de McDonald's 🍔🥗

Proyecto de análisis exploratorio de datos (EDA) utilizando **Python** y **Pandas** para comparar la densidad calórica entre los Chicken McNuggets y las ensaladas de McDonald's.

## Base de datos
- **Dataset:** *Nutrition Facts for McDonald's Menu* (`menu.csv`, 260 productos en total).
- **Fuente:** [Kaggle](https://www.kaggle.com/datasets/mcdonalds/nutrition-facts)

## Hipótesis
> *"Los Nuggets son más saludables (tienen menor densidad calórica) que las ensaladas en McDonald's."*

## Cómo la resolví
1. **Exploración inicial:** Revisé la estructura del dataset, los tipos de datos (`df.info()`) y la distribución de las categorías y tamaños de porción (`Serving Size`)[cite: 1].
2. **Limpieza y estandarización de datos:** 
   - Clasifiqué los registros entre `"Bebida"` y `"Comida"` según la unidad de medida en `Serving Size`[cite: 1].
   - Extraje y convertí a valor numérico (`float`) el peso en onzas (`oz`) para tener todas las porciones en una misma unidad comparable[cite: 1].
3. **Agrupación y filtrado:** Creé una nueva columna (`Cat3`) filtrando la columna `Item` para separar los productos en tres grupos: `Nuggets` (5 presentaciones), `Salad` (7 presentaciones) y `Other` (248 productos)[cite: 1].
4. **Cálculo de densidad calórica:** Dividí las calorías totales (`Calories`) entre el tamaño de la porción en onzas (`Serving Size`) para obtener las **calorías por onza** de cada producto y calculé el promedio por grupo[cite: 1].

## Resultado
**Hipótesis refutada ❌:** Los Nuggets tienen en promedio más del triple de calorías por onza que las ensaladas.

| Categoría | Productos analizados | Promedio de calorías por oz |
| :--- | :---: | :---: |
| **Nuggets** | 5 | **82.47 kcal/oz** |
| **Ensaladas (Salad)** | 7 | **24.39 kcal/oz** |

## Tecnologías y estructura del proyecto
- **Lenguaje:** Python 3
- **Librerías:** `pandas`[cite: 1]
- **Archivos:**
  - `case.py`: Script con la limpieza, transformación y cálculo de resultados[cite: 1].
  - `menu.csv`: Dataset con la información nutricional del menú.

---
Hecho por **Diego** en **Algorithmics**.
