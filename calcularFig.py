import pandas as pd
from figuras.py import (
    area_circulo, perimetro_circulo,
    area_triangulo, perimetro_triangulo,
    area_rectangulo, perimetro_rectangulo
)

def calcular_area_perimetro(row):
    figura = row['FIGURA']
    medida1 = float(row['MEDIDA1'])
    medida2 = float(row['MEDIDA2'])
    if figura == 'c':
        area = area_circulo(medida1)
        perimetro = perimetro_circulo(medida1)
    elif figura == 't':
        area = area_triangulo(medida1, medida2)
        perimetro = perimetro_triangulo(medida1, medida2)
    elif figura == 'r':
        area = area_rectangulo(medida1, medida2)
        perimetro = perimetro_rectangulo(medida1, medida2)
    else:
        area = perimetro = None
    return pd.Series({'AREA': round(area, 2), 'PERIMETRO': round(perimetro, 2)})

df = pd.read_csv('figuras.csv')
df[['AREA', 'PERIMETRO']] = df.apply(calcular_area_perimetro, axis=1)
df.to_csv('info_figuras.csv', index=False)
