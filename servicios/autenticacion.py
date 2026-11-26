from database.consultas import obtener_usuario

def login(username, password):
    usuario = obtener_usuario(username)

    if not usuario:
        return None

    usuario = usuario[0]

    if usuario["password_hash"] != password:
        return None

    return usuario

def es_cocina(usuario):
    return usuario["rol"] == "cocina"

def es_administrador(usuario):
    return usuario["rol"] == "administrador"