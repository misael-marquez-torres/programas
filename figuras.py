import math

def rectangulo(base, altura):
	area = base * altura
	perimetro = 2 * (base + altura)

def triangulo(base, altura):
	area = base * altura / 2
	perimetro = base + altura + math.sqrt(base**2 + altura**2)

def circulo(radio):
	area = 3.14 * radio**2
	perimetro = 3.1416 * (radio * 2)
