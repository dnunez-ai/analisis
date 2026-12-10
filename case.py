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