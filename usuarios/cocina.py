import streamlit as st

from database.consultas import (
    obtener_recetas,
    obtener_ingredientes_receta,
    guardar_orden,
    guardar_detalle_resultados
)

from servicios.calculos import calcular_servicio


# Unidades de compra de cada ingrediente
UNIDADES_COMPRA = {
    "Cebolla": ("unidad", "unidades"),
    "Arroz": ("paquete", "paquetes"),
    "Pollo": ("unidad", "unidades"),
    "Carne molida": ("paquete", "paquetes"),
    "Papa": ("kg", "kg"),
    "Tomate": ("kg", "kg"),
    "Fideos": ("paquete", "paquetes"),
    "Lechuga": ("unidad", "unidades"),
    "Huevo": ("bandeja de 12 huevos", "bandejas de 12 huevos"),
    "Aceite": ("litro", "litros")
}


def mostrar_vista_cocina():

    st.title("Panel Cocina")

    recetas = obtener_recetas()

    opciones = {
        receta["nombre"]: receta["id"]
        for receta in recetas
    }

    receta_seleccionada = st.selectbox(
        "Seleccione menú",
        list(opciones.keys())
    )

    comensales = st.text_input(
        "Cantidad de comensales",
        value="1"
    )

    if st.button("Generar orden"):

        # Validar cantidad de comensales
        try:
            comensales = int(comensales)

            if comensales <= 0:
                st.error(
                    "La cantidad de comensales debe ser mayor a cero."
                )
                return

        except ValueError:
            st.error(
                "Error: debe ingresar un número entero, sin decimales."
            )
            return

        receta_id = opciones[receta_seleccionada]

        ingredientes = obtener_ingredientes_receta(receta_id)

        resultado = calcular_servicio(comensales, ingredientes)

        usuario = st.session_state.usuario

        # Datos generales de la orden
        datos_orden = {
            "receta_id": receta_id,
            "usuario_id": usuario["id"],
            "cantidad_comensales": comensales,
            "costo_total": resultado["costo_total"],
            "costo_por_plato": resultado["costo_por_plato"],
            "perdida_merma": resultado["perdida_total"],
            "precio_venta_plato": resultado["precio_venta"]
        }

        # Guardar resultados en Supabase
        try:

            orden_guardada = guardar_orden(datos_orden)

            orden_id = orden_guardada[0]["id"]

            lista_detalles = []

            for item in resultado["detalle"]:

                datos_detalle = {
                    "orden_id": orden_id,
                    "ingrediente_id": item["ingrediente_id"],
                    "cantidad_requerida": item["requerido"],
                    "cantidad_comprada": item["comprado"],
                    "merma": item["merma"],
                    "costo_utilizado": item["costo_utilizado"],
                    "costo_merma": item["costo_merma"]
                }

                lista_detalles.append(datos_detalle)

            guardar_detalle_resultados(lista_detalles)

            st.success(
                "Orden generada y guardada correctamente."
            )

        except Exception:

            st.error(
                "Error al guardar la orden o sus detalles en Supabase."
            )
            return

        # Mostrar ingredientes con sus unidades de compra
        st.subheader("Ingredientes necesarios")

        for item in resultado["detalle"]:

            nombre = item["ingrediente"]
            cantidad = item["comprado"]

            singular, plural = UNIDADES_COMPRA[nombre]

            if cantidad == 1:
                unidad = singular
            else:
                unidad = plural

            st.write(f"• {nombre} → {cantidad} {unidad}")
