import csv
import math

def calcular_area_perimetro(figura, medida1, medida2):
    if figura == 'c':  # círculo
        area = math.pi * medida1 ** 2
        perimetro = 2 * math.pi * medida1
    elif figura == 't':  # triángulo (rectángulo)
        area = (medida1 * medida2) / 2
        perimetro = medida1 + medida2 + math.sqrt(medida1**2 + medida2**2)
    elif figura == 'r':  # rectángulo
        area = medida1 * medida2
        perimetro = 2 * (medida1 + medida2)
    else:
        area = perimetro = None
    return area, perimetro

with open('figuras.csv', 'r') as fin:
    reader = csv.DictReader(fin)
    figuras = [row for row in reader]

for figura in figuras:
    tipo = figura['FIGURA']
    medida1 = float(figura['MEDIDA1'])
    medida2 = float(figura['MEDIDA2'])
    area, perimetro = calcular_area_perimetro(tipo, medida1, medida2)
    figura['AREA'] = round(area, 2)
    figura['PERIMETRO'] = round(perimetro, 2)

with open('info_figuras.csv', 'w', newline='') as fout:
    fieldnames = ['FIGURA', 'MEDIDA1', 'MEDIDA2', 'AREA', 'PERIMETRO']
    writer = csv.DictWriter(fout, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(figuras)

for figura in figuras:
    print(figura)
