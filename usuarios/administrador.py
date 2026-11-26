# ============================================
# EVALUACION N°3 - PROGRAMACION AVANZADA
# Alumno: Lucas Pino Belloni
# Curso: I CRIM Sistemas de Armas
# Fecha: 26 de noviembre de 2026
# Librerias: Streamlit y Pandas
# Modulo: Panel de control administrador
# ============================================

import streamlit as st
import pandas as pd

from servicios.gestion_tda import mostrar_gestion_tda

from servicios.gestion_prioridad import mostrar_cola_prioridad

from database.consultas import (
    obtener_ordenes,
    obtener_detalle_resultados
)


# Unidades fisicas de cada ingrediente
UNIDADES_COMPRA = {
    "Cebolla": "unidades",
    "Arroz": "paquetes",
    "Pollo": "unidades",
    "Carne molida": "paquetes",
    "Papa": "kg",
    "Tomate": "kg",
    "Fideos": "paquetes",
    "Lechuga": "unidades",
    "Huevo": "bandejas de 12 huevos",
    "Aceite": "litros"
}


# Formato monetario chileno
def formato_moneda(valor):

    return "$" + f"{valor:,.0f}".replace(",", ".")


# Calcular merma en unidades fisicas
def calcular_merma_fisica(fila):

    comprado = float(fila["cantidad_comprada"])
    costo_total = float(fila["costo_utilizado"])
    costo_merma = float(fila["costo_merma"])

    if comprado <= 0 or costo_total <= 0:
        return 0

    costo_unitario = costo_total / comprado

    merma_fisica = costo_merma / costo_unitario

    return round(merma_fisica, 4)


def mostrar_vista_administrador():

    st.title("Panel Administrador")

    # Obtener informacion desde Supabase
    ordenes = obtener_ordenes()
    detalles = obtener_detalle_resultados()

    if not ordenes:

        st.warning("No existen órdenes registradas.")

        mostrar_gestion_tda(ordenes)
        mostrar_cola_prioridad(ordenes)

        return

    # Crear DataFrame de ordenes
    df = pd.DataFrame(ordenes)

    df["menu"] = df["recetas"].apply(
        lambda x: x["nombre"] if x else "Sin nombre"
    )

    # Calcular ventas proyectadas
    df["ventas_proyectadas"] = (
        df["precio_venta_plato"] *
        df["cantidad_comensales"]
    ).round(2)

    # =====================================
    # INDICADORES GERENCIALES
    # =====================================

    st.subheader("Indicadores gerenciales")

    col1, col2, col3, col4 = st.columns(4)

    with col1:

        st.metric(
            "Servicios realizados",
            len(df)
        )

    with col2:

        st.metric(
            "Costo total",
            formato_moneda(df["costo_total"].sum())
        )

    with col3:

        st.metric(
            "Pérdidas por merma",
            formato_moneda(df["perdida_merma"].sum())
        )

    with col4:

        st.metric(
            "Ventas proyectadas",
            formato_moneda(df["ventas_proyectadas"].sum())
        )

    st.divider()

    # =====================================
    # HISTORIAL DE PREPARACIONES
    # =====================================

    st.subheader("Historial de preparaciones")

    menus = ["Todos"] + sorted(
        df["menu"].unique().tolist()
    )

    menu_seleccionado = st.selectbox(
        "Filtrar por menú",
        menus
    )

    df_filtrado = df.copy()

    if menu_seleccionado != "Todos":

        df_filtrado = df[
            df["menu"] == menu_seleccionado
        ].copy()

    historial = df_filtrado[[
        "id",
        "menu",
        "cantidad_comensales",
        "costo_total",
        "costo_por_plato",
        "perdida_merma",
        "precio_venta_plato",
        "ventas_proyectadas",
        "fecha_creacion"
    ]].rename(columns={

        "id": "Orden",
        "menu": "Menú",
        "cantidad_comensales": "Comensales",
        "costo_total": "Costo total ($)",
        "costo_por_plato": "Costo por plato ($)",
        "perdida_merma": "Pérdida por merma ($)",
        "precio_venta_plato": "Precio por plato ($)",
        "ventas_proyectadas": "Ventas proyectadas ($)",
        "fecha_creacion": "Fecha"

    })

    st.dataframe(
        historial,
        use_container_width=True,
        hide_index=True
    )

    st.divider()

    # =====================================
    # DESGLOSE DE INGREDIENTES Y MERMAS
    # =====================================

    st.subheader("Desglose de ingredientes y mermas")

    df_detalles = pd.DataFrame()

    if detalles:

        df_detalles = pd.DataFrame(detalles)

        # Obtener nombre del ingrediente
        df_detalles["ingrediente"] = (
            df_detalles["ingredientes"].apply(
                lambda x: x["nombre"] if x else "Sin nombre"
            )
        )

        # Filtrar detalles segun menu seleccionado
        df_detalles = df_detalles[
            df_detalles["orden_id"].isin(
                df_filtrado["id"]
            )
        ].copy()

        if not df_detalles.empty:

            # Asignar unidad fisica
            df_detalles["unidad_compra"] = (
                df_detalles["ingrediente"]
                .map(UNIDADES_COMPRA)
                .fillna("unidades")
            )

            # Convertir merma a unidades fisicas
            df_detalles["merma_fisica"] = (
                df_detalles.apply(
                    calcular_merma_fisica,
                    axis=1
                )
            )

            # Ordenar desde la orden mas reciente
            df_detalles = df_detalles.sort_values(
                by="orden_id",
                ascending=False
            )

            tabla_detalles = df_detalles[[
                "orden_id",
                "ingrediente",
                "cantidad_requerida",
                "cantidad_comprada",
                "unidad_compra",
                "merma_fisica",
                "costo_utilizado",
                "costo_merma"
            ]].rename(columns={

                "orden_id": "Orden",
                "ingrediente": "Ingrediente",
                "cantidad_requerida": "Requerido (porciones eq.)",
                "cantidad_comprada": "Cantidad comprada",
                "unidad_compra": "Unidad física",
                "merma_fisica": "Merma física",
                "costo_utilizado": "Costo ($)",
                "costo_merma": "Pérdida por merma ($)"

            })

            st.dataframe(
                tabla_detalles,
                use_container_width=True,
                hide_index=True
            )

        else:

            st.warning(
                "No existen detalles para el menú seleccionado."
            )

    else:

        st.warning("No existen detalles registrados.")

    st.divider()

    # =====================================
    # ANALISIS DE COSTOS Y MERMAS
    # =====================================

    st.subheader("Análisis de costos y mermas")

    costos_menu = df_filtrado.groupby("menu")[[
        "costo_total",
        "perdida_merma"
    ]].sum()

    # Separar costo aprovechado y costo perdido
    costos_menu["Costo aprovechado"] = (
        costos_menu["costo_total"] -
        costos_menu["perdida_merma"]
    )

    costos_menu["Pérdida por merma"] = (
        costos_menu["perdida_merma"]
    )

    st.write(
        "Distribución del costo total por menú"
    )

    st.bar_chart(
        costos_menu[[
            "Costo aprovechado",
            "Pérdida por merma"
        ]]
    )

    st.caption(
        "El costo aprovechado más la pérdida por merma "
        "corresponde al costo total de compra."
    )

    # =====================================
    # MENUS CON MAYORES PERDIDAS
    # =====================================

    st.subheader("Menús con mayores pérdidas")

    perdidas_menu = (
        df_filtrado.groupby("menu")["perdida_merma"]
        .sum()
        .sort_values(ascending=False)
    )

    st.bar_chart(perdidas_menu)

    # =====================================
    # INGREDIENTES CON MAYORES PERDIDAS
    # =====================================

    st.subheader("Ingredientes con mayores pérdidas")

    if not df_detalles.empty:

        perdidas_ingredientes = (
            df_detalles.groupby("ingrediente")["costo_merma"]
            .sum()
            .sort_values(ascending=False)
        )

        st.bar_chart(perdidas_ingredientes)

        tabla_perdidas = (
            perdidas_ingredientes
            .reset_index()
            .rename(columns={

                "ingrediente": "Ingrediente",
                "costo_merma": "Pérdida acumulada ($)"

            })
        )

        st.dataframe(
            tabla_perdidas,
            use_container_width=True,
            hide_index=True
        )

    else:

        st.warning(
            "No existen datos para generar el gráfico."
        )

    # =====================================
    # GESTION DE TIPOS DE DATOS ABSTRACTOS
    # =====================================

    # Listas, pilas, colas, arboles y grafos.
    # Busqueda secuencial y ordenamiento.
    mostrar_gestion_tda(ordenes)

    # =====================================
    # COLA CON PRIORIDAD
    # =====================================

    # Priorizar ordenes segun su perdida economica.
    mostrar_cola_prioridad(ordenes)