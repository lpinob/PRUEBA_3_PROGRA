from servicios.ingrediente import Ingrediente


# Factores de conversion a porciones equivalentes
FACTORES_CONVERSION = {
    "Cebolla": 4,
    "Arroz": 1,
    "Pollo": 1,
    "Carne molida": 1,
    "Papa": 1,
    "Tomate": 1,
    "Fideos": 1,
    "Lechuga": 10,
    "Huevo": 1,
    "Aceite": 1
}


def calcular_servicio(comensales, ingredientes):

    detalle = []
    costo_total = 0
    perdida_total = 0

    for item in ingredientes:

        nombre = item["ingredientes"]["nombre"]

        # Crear objeto de la clase Ingrediente
        ingrediente = Ingrediente(
            id=item["ingrediente_id"],
            nombre=nombre,
            costo=float(item["ingredientes"]["costo"]),
            rendimiento=float(item["ingredientes"]["rendimiento"]),
            cantidad_base=float(item["cantidad_base"]),
            factor=FACTORES_CONVERSION[nombre]
        )

        # Aplicar los metodos del objeto
        requerido = ingrediente.calcular_requerido(comensales)
        comprado = ingrediente.calcular_compra(requerido)
        merma = ingrediente.calcular_merma(requerido, comprado)
        costo = ingrediente.calcular_costo(comprado)
        perdida = ingrediente.calcular_perdida(merma)

        # Acumular costos y perdidas
        costo_total += costo
        perdida_total += perdida

        # Almacenar resultados en una lista
        detalle.append({
            "ingrediente_id": ingrediente.id,
            "ingrediente": ingrediente.nombre,
            "requerido": round(requerido, 2),
            "comprado": comprado,
            "merma": round(merma, 2),
            "costo_utilizado": round(costo, 2),
            "costo_merma": round(perdida, 2)
        })

    # Calcular costo y precio de venta por plato
    costo_por_plato = costo_total / comensales
    precio_venta = costo_por_plato * 1.25

    return {
        "detalle": detalle,
        "costo_total": round(costo_total, 2),
        "perdida_total": round(perdida_total, 2),
        "costo_por_plato": round(costo_por_plato, 2),
        "precio_venta": round(precio_venta, 2)
    }