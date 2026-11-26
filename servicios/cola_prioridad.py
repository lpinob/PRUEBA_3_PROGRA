# Cola con prioridad para analizar perdidas por merma.
# Se utiliza heapq para priorizar las mayores perdidas.

import heapq


class ColaPrioridad:

    def __init__(self):

        self.elementos = []
        self.contador = 0

    def encolar(self, orden):

        # La mayor perdida tiene mayor prioridad.
        prioridad = -float(orden["perdida_merma"])

        heapq.heappush(
            self.elementos,
            (prioridad, self.contador, orden)
        )

        self.contador += 1

    def desencolar(self):

        if not self.esta_vacia():

            return heapq.heappop(self.elementos)[2]

        return None

    def frente(self):

        if not self.esta_vacia():

            return self.elementos[0][2]

        return None

    def esta_vacia(self):

        return len(self.elementos) == 0

    def cantidad(self):

        return len(self.elementos)