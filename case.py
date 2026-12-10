#escribe tu código aquí

import pandas as pd
df = pd.read_csv('menu.csv')

print(df.info())

# Los nuggets del mc donalds son más saludables que las ensaladas

print(df["Serving Size"].value_counts())



def add_category(valor):
    valor = str(valor).lower()

    if "cup" in valor:
        return "Bebida"
    else:
        return "Comida"

df["Cat2"] = df["Serving Size"].apply(add_category)


def clean(valor):
    valor = str(valor).lower()

    if "cup" in valor:
        valor = float(valor[0:2])
        return valor
    else:
        valor = float(valor.split(" ")[0])
        return valor

df["Serving Size"] = df["Serving Size"].apply(clean)
print(df["Serving Size"].value_counts())

print(df.info())

print(df["Category"].value_counts())

def cat3(valor):
    if "Nuggets" in valor:
        return "Nuggets"
    elif "Salad" in valor:
        return "Salad"
    else:
        return "Other"

df["Cat3"] = df["Item"].apply(cat3)

print(df["Cat3"].value_counts())

print("Calorias x oz")

nuggets = df[df["Cat3"] == "Nuggets"]

calxoznugg = nuggets["Calories"] / nuggets["Serving Size"]

print("Nuggets:", calxoznugg.mean())

salad = df[df["Cat3"] == "Salad"]

calxozsalad = salad["Calories"] / salad["Serving Size"]

print("Salad:", calxozsalad.mean())

import matplotlib.pyplot as plt

# --- Gráfica 1: Cantidad de productos por Category ---
conteo_categoria = df["Category"].value_counts()
print("\n--- Gráfica 1: Cantidad de productos por Category ---")
for cat, cant in conteo_categoria.items():
    print(f"{cat}: {cant}")

plt.figure(figsize=(10, 5))
plt.barh(conteo_categoria.index[::-1], conteo_categoria.values[::-1])
plt.title("Coffee & Tea concentra más productos que cualquier otra categoría")
plt.xlabel("Cantidad de productos")
plt.ylabel("Categoría del menú (Category)")
plt.savefig("grafica1.png", dpi=150, bbox_inches="tight")
plt.close()

# --- Gráfica 2: Cantidad de productos por Cat2 ---
conteo_cat2 = df["Cat2"].value_counts()
print("\n--- Gráfica 2: Cantidad de productos por Cat2 ---")
for tipo, cant in conteo_cat2.items():
    print(f"{tipo}: {cant}")

plt.figure(figsize=(7, 5))
plt.bar(conteo_cat2.index, conteo_cat2.values)
plt.title("La clasificación Bebida supera en cantidad a Comida en el menú")
plt.xlabel("Clasificación (Cat2)")
plt.ylabel("Cantidad de productos")
plt.savefig("grafica2.png", dpi=150, bbox_inches="tight")
plt.close()

# --- Gráfica 3: Promedio de Calories por Category ---
prom_calorias_cat = df.groupby("Category")["Calories"].mean().sort_values()
print("\n--- Gráfica 3: Promedio de Calories por Category ---")
for cat, prom in prom_calorias_cat.items():
    print(f"{cat}: {prom:.2f}")

plt.figure(figsize=(10, 5))
plt.barh(prom_calorias_cat.index, prom_calorias_cat.values)
plt.title("Chicken & Fish registra el mayor promedio de calorías por categoría")
plt.xlabel("Promedio de calorías (Calories)")
plt.ylabel("Categoría del menú (Category)")
plt.savefig("grafica3.png", dpi=150, bbox_inches="tight")
plt.close()

# --- Gráfica 4: Promedio de calorías por oz (nuggets vs salad) ---
prom_nuggets = calxoznugg.mean()
prom_salad = calxozsalad.mean()
print("\n--- Gráfica 4: Promedio de calorías por oz (Nuggets vs Salad) ---")
print(f"Nuggets: {prom_nuggets:.2f}")
print(f"Salad: {prom_salad:.2f}")

plt.figure(figsize=(7, 5))
plt.bar(["Nuggets", "Salad"], [prom_nuggets, prom_salad])
plt.title("Los Nuggets tienen más calorías por onza en promedio que las ensaladas")
plt.xlabel("Grupo (Cat3)")
plt.ylabel("Promedio de calorías por onza")
plt.savefig("grafica4.png", dpi=150, bbox_inches="tight")
plt.close()

# --- Gráfica 5: Calorías por oz por producto en Nuggets y Salad ---
nuggets_plot = nuggets.assign(cal_por_oz=calxoznugg)
salad_plot = salad.assign(cal_por_oz=calxozsalad)
comparacion_items = pd.concat([nuggets_plot, salad_plot]).sort_values("cal_por_oz")

print("\n--- Gráfica 5: Calorías por oz por producto (Nuggets y Salad) ---")
for _, fila in comparacion_items.iterrows():
    print(f"{fila['Item']} ({fila['Cat3']}): {fila['cal_por_oz']:.2f}")

plt.figure(figsize=(10, 6))
plt.barh(comparacion_items["Item"], comparacion_items["cal_por_oz"])
plt.title("Cada porción de Nuggets supera en calorías por onza a todas las ensaladas")
plt.xlabel("Calorías por onza")
plt.ylabel("Producto (Item)")
plt.savefig("grafica5.png", dpi=150, bbox_inches="tight")
plt.close()