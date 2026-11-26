import streamlit as st
import pandas as pd

from servicios.cola_prioridad import ColaPrioridad


def mostrar_cola_prioridad(ordenes):

    st.divider()

    st.header("Control de órdenes prioritarias")

    st.caption(
        "Órdenes priorizadas según su pérdida económica por merma."
    )

    cola = ColaPrioridad()

    # Incorporar las ordenes a la cola con prioridad
    for orden in ordenes:

        cola.encolar(orden)

    if cola.esta_vacia():

        st.warning("No existen órdenes registradas.")
        return

    # Identificar la orden con mayor perdida
    prioritaria = cola.frente()

    col1, col2 = st.columns(2)

    with col1:

        st.metric(
            "Orden de mayor prioridad",
            prioritaria["id"]
        )

    with col2:

        st.metric(
            "Pérdida económica ($)",
            prioritaria["perdida_merma"]
        )

    st.write(
        "Menú prioritario:",
        prioritaria["recetas"]["nombre"]
    )

    tabla = []
    posicion = 1

    # Extraer las ordenes segun su prioridad
    while not cola.esta_vacia():

        orden = cola.desencolar()

        tabla.append({

            "Prioridad": posicion,
            "Orden": orden["id"],
            "Menú": orden["recetas"]["nombre"],
            "Comensales": orden["cantidad_comensales"],
            "Pérdida por merma ($)": orden["perdida_merma"]

        })

        posicion += 1

    st.dataframe(
        pd.DataFrame(tabla),
        hide_index=True,
        use_container_width=True
    )