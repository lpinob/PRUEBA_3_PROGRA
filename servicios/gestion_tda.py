import streamlit as st
import pandas as pd

from servicios.estructuras import Pila, Cola, Arbol, Grafo

from database.consultas import (
    obtener_recetas,
    obtener_ingredientes_receta
)

from servicios.algoritmos import (
    busqueda_secuencial,
    ordenamiento_burbuja,
    ordenamiento_seleccion,
    ordenamiento_externo
)


def mostrar_gestion_tda(ordenes):

    st.divider()
    st.header("Gestión de órdenes y recetas")

    pila = Pila()
    cola = Cola()
    arbol = Arbol()
    grafo = Grafo()

    ordenes_cronologicas = sorted(
        ordenes,
        key=lambda orden: orden["id"]
    )

    # =====================================
    # PILA Y COLA
    # =====================================

    for orden in ordenes_cronologicas:

        pila.apilar(orden)
        cola.encolar(orden)

    st.subheader("Control de órdenes")

    col1, col2 = st.columns(2)

    with col1:

        ultima = pila.cima()

        if ultima:

            st.metric(
                "Última orden registrada (Pila)",
                ultima["id"]
            )

            st.write(ultima["recetas"]["nombre"])

    with col2:

        primera = cola.frente()

        if primera:

            st.metric(
                "Primera orden registrada (Cola)",
                primera["id"]
            )

            st.write(primera["recetas"]["nombre"])

    tipo_recorrido = st.radio(
        "Orden de consulta",
        [
            "Más recientes primero",
            "Más antiguas primero"
        ]
    )

    historial = []

    if tipo_recorrido == "Más recientes primero":

        while not pila.esta_vacia():

            historial.append(pila.desapilar())

    else:

        while not cola.esta_vacia():

            historial.append(cola.desencolar())

    if historial:

        tabla = []

        for orden in historial:

            tabla.append({
                "Orden": orden["id"],
                "Menú": orden["recetas"]["nombre"],
                "Comensales": orden["cantidad_comensales"]
            })

        st.dataframe(
            pd.DataFrame(tabla),
            hide_index=True,
            use_container_width=True
        )

    # =====================================
    # ARBOL BINARIO
    # =====================================

    st.subheader("Búsqueda de recetas")

    recetas = obtener_recetas()

    for receta in recetas:

        arbol.insertar(
            receta["nombre"],
            receta
        )

    recetas_ordenadas = arbol.recorrido_inorden()

    nombres = [
        receta["nombre"]
        for receta in recetas_ordenadas
    ]

    if nombres:

        menu = st.selectbox(
            "Buscar receta en el árbol",
            nombres,
            key="buscar_arbol"
        )

        receta_encontrada = arbol.buscar(menu)

        if receta_encontrada:

            st.success(
                f"Receta encontrada: "
                f"{receta_encontrada['nombre']}"
            )

            st.write(
                f"ID de receta: "
                f"{receta_encontrada['id']}"
            )

    # =====================================
    # GRAFO
    # =====================================

    st.subheader(
        "Relación entre menús e ingredientes"
    )

    nombres_ingredientes = set()

    for receta in recetas:

        ingredientes = obtener_ingredientes_receta(
            receta["id"]
        )

        for item in ingredientes:

            nombre = item["ingredientes"]["nombre"]

            grafo.agregar_arista(
                receta["nombre"],
                nombre
            )

            nombres_ingredientes.add(nombre)

    if nombres_ingredientes:

        ingrediente = st.selectbox(
            "Seleccione un ingrediente",
            sorted(nombres_ingredientes)
        )

        menus_relacionados = grafo.obtener_vecinos(
            ingrediente
        )

        st.write(
            f"Menús que utilizan {ingrediente}:"
        )

        for nombre_menu in menus_relacionados:

            st.write(f"• {nombre_menu}")

        st.metric(
            "Cantidad de menús relacionados",
            len(menus_relacionados)
        )

    # =====================================
    # ALGORITMOS DE BUSQUEDA Y ORDENAMIENTO
    # =====================================

    st.divider()

    st.header("Algoritmos de búsqueda y ordenamiento")

    if not ordenes:

        st.warning("No existen órdenes para analizar.")
        return

    # =====================================
    # BUSQUEDA SECUENCIAL
    # =====================================

    st.subheader("Búsqueda secuencial de órdenes")

    id_buscado = st.number_input(
        "Ingrese el número de orden",
        min_value=1,
        step=1
    )

    if st.button("Buscar orden"):

        encontrada = busqueda_secuencial(
            ordenes,
            int(id_buscado)
        )

        if encontrada:

            st.success("Orden encontrada correctamente.")

            st.write(
                "Menú:",
                encontrada["recetas"]["nombre"]
            )

            st.write(
                "Comensales:",
                encontrada["cantidad_comensales"]
            )

            st.write(
                "Costo total ($):",
                encontrada["costo_total"]
            )

            st.write(
                "Pérdida por merma ($):",
                encontrada["perdida_merma"]
            )

        else:

            st.error("La orden ingresada no existe.")

    # =====================================
    # ORDENAMIENTO INTERNO Y EXTERNO
    # =====================================

    st.subheader("Ordenamiento de órdenes")

    algoritmo = st.selectbox(
        "Seleccione algoritmo",
        [
            "Burbuja",
            "Selección",
            "Ordenamiento externo"
        ]
    )

    campos = {
        "Costo total": "costo_total",
        "Pérdida por merma": "perdida_merma",
        "Cantidad de comensales": "cantidad_comensales"
    }

    criterio = st.selectbox(
        "Seleccione criterio de ordenamiento",
        list(campos.keys())
    )

    campo = campos[criterio]

    if algoritmo == "Ordenamiento externo":

        tamano_bloque = st.number_input(
            "Cantidad de registros por bloque",
            min_value=1,
            value=5,
            step=1
        )

    if st.button("Ordenar registros"):

        if algoritmo == "Burbuja":

            resultado = ordenamiento_burbuja(
                ordenes,
                campo
            )

            st.success(
                "Ordenamiento burbuja: menor a mayor."
            )

        elif algoritmo == "Selección":

            resultado = ordenamiento_seleccion(
                ordenes,
                campo
            )

            st.success(
                "Ordenamiento selección: mayor a menor."
            )

        else:

            resultado = ordenamiento_externo(
                ordenes,
                campo,
                int(tamano_bloque)
            )

            st.success(
                "Ordenamiento externo: menor a mayor."
            )

        tabla_ordenada = []

        for orden in resultado:

            tabla_ordenada.append({

                "Orden": orden["id"],

                "Menú": orden["recetas"]["nombre"],

                "Comensales":
                    orden["cantidad_comensales"],

                "Costo total ($)":
                    orden["costo_total"],

                "Pérdida por merma ($)":
                    orden["perdida_merma"]

            })

        st.dataframe(
            pd.DataFrame(tabla_ordenada),
            hide_index=True,
            use_container_width=True
        ) 