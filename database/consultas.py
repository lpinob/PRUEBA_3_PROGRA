from database.conexion import supabase


# Obtener usuario registrado
def obtener_usuario(username):

    resultado = (
        supabase.table("usuarios")
        .select("*")
        .eq("username", username)
        .execute()
    )

    return resultado.data


# Obtener todas las recetas
def obtener_recetas():

    resultado = (
        supabase.table("recetas")
        .select("*")
        .order("nombre")
        .execute()
    )

    return resultado.data


# Obtener receta mediante su ID
def obtener_receta_por_id(receta_id):

    resultado = (
        supabase.table("recetas")
        .select("*")
        .eq("id", receta_id)
        .execute()
    )

    return resultado.data


# Obtener ingredientes de una receta
def obtener_ingredientes_receta(receta_id):

    resultado = (
        supabase.table("detalle_recetas")
        .select("""
            ingrediente_id,
            cantidad_base,
            ingredientes (
                nombre,
                costo,
                rendimiento
            )
        """)
        .eq("receta_id", receta_id)
        .execute()
    )

    return resultado.data


# Guardar orden de preparacion
def guardar_orden(datos):

    resultado = (
        supabase.table("ordenes")
        .insert(datos)
        .execute()
    )

    return resultado.data


# Obtener historial de ordenes
def obtener_ordenes():

    resultado = (
        supabase.table("ordenes")
        .select("*, recetas(nombre)")
        .order("fecha_creacion", desc=True)
        .execute()
    )

    return resultado.data


# Guardar detalle de ingredientes y mermas
def guardar_detalle_resultados(lista_detalles):

    resultado = (
        supabase.table("detalle_resultados")
        .insert(lista_detalles)
        .execute()
    )

    return resultado.data


# Obtener detalles para el administrador
def obtener_detalle_resultados():

    resultado = (
        supabase.table("detalle_resultados")
        .select("""
            *,
            ingredientes (
                nombre,
                unidad_medida,
                rendimiento,
                costo
            )
        """)
        .execute()
    )

    return resultado.data