from collections import deque


# =====================================
# TDA PILA - LIFO
# =====================================

class Pila:

    def __init__(self):
        self.elementos = []

    def apilar(self, elemento):
        self.elementos.append(elemento)

    def desapilar(self):
        if not self.esta_vacia():
            return self.elementos.pop()
        return None

    def cima(self):
        if not self.esta_vacia():
            return self.elementos[-1]
        return None

    def esta_vacia(self):
        return len(self.elementos) == 0

    def cantidad(self):
        return len(self.elementos)


# =====================================
# TDA COLA - FIFO
# =====================================

class Cola:

    def __init__(self):
        self.elementos = deque()

    def encolar(self, elemento):
        self.elementos.append(elemento)

    def desencolar(self):
        if not self.esta_vacia():
            return self.elementos.popleft()
        return None

    def frente(self):
        if not self.esta_vacia():
            return self.elementos[0]
        return None

    def esta_vacia(self):
        return len(self.elementos) == 0

    def cantidad(self):
        return len(self.elementos)


# =====================================
# TDA ARBOL BINARIO DE BUSQUEDA
# =====================================

class Nodo:

    def __init__(self, nombre, datos):
        self.nombre = nombre
        self.datos = datos
        self.izquierda = None
        self.derecha = None


class Arbol:

    def __init__(self):
        self.raiz = None

    def insertar(self, nombre, datos):

        self.raiz = self._insertar(
            self.raiz, nombre, datos
        )

    def _insertar(self, nodo, nombre, datos):

        if nodo is None:
            return Nodo(nombre, datos)

        if nombre < nodo.nombre:

            nodo.izquierda = self._insertar(
                nodo.izquierda, nombre, datos
            )

        elif nombre > nodo.nombre:

            nodo.derecha = self._insertar(
                nodo.derecha, nombre, datos
            )

        else:
            nodo.datos = datos

        return nodo

    def buscar(self, nombre):

        actual = self.raiz

        while actual is not None:

            if nombre == actual.nombre:
                return actual.datos

            elif nombre < actual.nombre:
                actual = actual.izquierda

            else:
                actual = actual.derecha

        return None

    def recorrido_inorden(self):

        resultado = []

        def recorrer(nodo):

            if nodo is not None:

                recorrer(nodo.izquierda)
                resultado.append(nodo.datos)
                recorrer(nodo.derecha)

        recorrer(self.raiz)

        return resultado


# =====================================
# TDA GRAFO
# =====================================

class Grafo:

    def __init__(self):
        self.adyacencias = {}

    def agregar_vertice(self, vertice):

        if vertice not in self.adyacencias:
            self.adyacencias[vertice] = []

    def agregar_arista(self, origen, destino):

        self.agregar_vertice(origen)
        self.agregar_vertice(destino)

        if destino not in self.adyacencias[origen]:
            self.adyacencias[origen].append(destino)

        if origen not in self.adyacencias[destino]:
            self.adyacencias[destino].append(origen)

    def obtener_vecinos(self, vertice):

        return self.adyacencias.get(vertice, [])

    def obtener_vertices(self):

        return list(self.adyacencias.keys()) 