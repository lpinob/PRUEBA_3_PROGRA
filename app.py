# ============================================
# EVALUACION N°3 - PROGRAMACION AVANZADA
# ============================================
# Alumno: Lucas Pino Belloni
# Curso: I CRIM Sistemas de Armas
# Profesor: Dr. Carlos Santibañez Rodriguez
# Fecha: 26 de noviembre de 2026
#
# Proyecto: Sistema de gestion de menus,
# costos y mermas.
#
# Librerias utilizadas:
# streamlit, supabase, pandas, math,
# collections, json, heapq, tempfile y os.
#
# Objetivo:
# Automatizar el calculo de ingredientes,
# costos, mermas y precios de venta mediante
# una aplicacion conectada a Supabase.
# ============================================
import streamlit as st
from servicios.autenticacion import (
    login,
    es_cocina,
    es_administrador
)
from usuarios.cocina import mostrar_vista_cocina
from usuarios.administrador import mostrar_vista_administrador
st.set_page_config(
    page_title="Prueba 3",
    layout="wide"
)
if "usuario" not in st.session_state:
    st.session_state.usuario = None
# LOGIN
if st.session_state.usuario is None:
    st.title("Sistema de Gestión de Menús")
    username = st.text_input("Usuario")
    password = st.text_input(
        "Contraseña",
        type="password"
    )
    if st.button("Ingresar"):
        usuario = login(username, password)
        if usuario:
            st.session_state.usuario = usuario
            st.rerun()
        else:
            st.error("Credenciales incorrectas")
# SISTEMA
else:
    usuario = st.session_state.usuario
    with st.sidebar:
        st.write(
            f"Usuario: {usuario['username']}"
        )
        st.write(
            f"Rol: {usuario['rol']}"
        )
        if st.button("Cerrar sesión"):
            st.session_state.usuario = None
            st.rerun()
    if es_cocina(usuario):
        mostrar_vista_cocina()
    elif es_administrador(usuario):
        mostrar_vista_administrador()