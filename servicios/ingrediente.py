import math


# Clase que representa un ingrediente de una receta
class Ingrediente:

    # Constructor de la clase
    def __init__(self, id, nombre, costo, rendimiento,
                 cantidad_base, factor):

        self.id = id
        self.nombre = nombre
        self.costo = costo
        self.rendimiento = rendimiento
        self.cantidad_base = cantidad_base
        self.factor = factor

    # Calcular cantidad requerida
    def calcular_requerido(self, comensales):

        return (self.cantidad_base * comensales / 4) * self.factor

    # Calcular unidades enteras de compra
    def calcular_compra(self, requerido):

        return math.ceil(requerido / self.rendimiento)

    # Calcular merma en porciones equivalentes
    def calcular_merma(self, requerido, comprado):

        return comprado * self.rendimiento - requerido

    # Calcular costo total del ingrediente
    def calcular_costo(self, comprado):

        return comprado * self.costo

    # Calcular perdida economica por merma
    def calcular_perdida(self, merma):

        return (merma / self.rendimiento) * self.costo 