import json
import heapq
import tempfile
import os


# =====================================
# BUSQUEDA SECUENCIAL
# =====================================

def busqueda_secuencial(ordenes, id_buscado):

    for orden in ordenes:

        if orden["id"] == id_buscado:
            return orden

    return None


# =====================================
# ORDENAMIENTO BURBUJA
# =====================================

def ordenamiento_burbuja(ordenes, campo):

    lista = ordenes.copy()
    n = len(lista)

    for i in range(n):

        intercambio = False

        for j in range(n - i - 1):

            if lista[j][campo] > lista[j + 1][campo]:

                lista[j], lista[j + 1] = (
                    lista[j + 1],
                    lista[j]
                )

                intercambio = True

        if not intercambio:
            break

    return lista


# =====================================
# ORDENAMIENTO POR SELECCION
# =====================================

def ordenamiento_seleccion(ordenes, campo):

    lista = ordenes.copy()
    n = len(lista)

    for i in range(n):

        mayor = i

        for j in range(i + 1, n):

            if lista[j][campo] > lista[mayor][campo]:
                mayor = j

        lista[i], lista[mayor] = (
            lista[mayor],
            lista[i]
        )

    return lista


# =====================================
# ORDENAMIENTO EXTERNO POR MEZCLA
# =====================================

def ordenamiento_externo(ordenes, campo, tamano_bloque=5):

    if tamano_bloque <= 0:
        raise ValueError("El tamaño del bloque debe ser positivo.")

    resultado = []

    # Crear carpeta temporal
    with tempfile.TemporaryDirectory() as carpeta:

        rutas = []

        # Dividir las ordenes en bloques
        for i in range(0, len(ordenes), tamano_bloque):

            bloque = ordenes[i:i + tamano_bloque]

            # Ordenar cada bloque internamente
            bloque = ordenamiento_burbuja(bloque, campo)

            ruta = os.path.join(
                carpeta,
                f"bloque_{i}.jsonl"
            )

            # Guardar bloque ordenado en disco
            with open(ruta, "w", encoding="utf-8") as archivo:

                for orden in bloque:

                    archivo.write(
                        json.dumps(orden, ensure_ascii=False)
                        + "\n"
                    )

            rutas.append(ruta)

        archivos = []

        try:

            # Abrir archivos temporales
            for ruta in rutas:

                archivos.append(
                    open(ruta, "r", encoding="utf-8")
                )

            # Leer registros progresivamente
            flujos = [
                map(json.loads, archivo)
                for archivo in archivos
            ]

            # Mezclar los bloques ordenados
            mezcla = heapq.merge(
                *flujos,
                key=lambda orden: orden[campo]
            )

            for orden in mezcla:
                resultado.append(orden)

        finally:

            # Cerrar archivos temporales
            for archivo in archivos:
                archivo.close()

    return resultado 