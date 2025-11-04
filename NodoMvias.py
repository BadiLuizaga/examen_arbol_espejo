class NodoMvias:
    def __init__(self, orden=3):
        if orden < 3:
            raise ValueError("El orden debe ser >= 3")
        self.orden = orden
        self.valores = []
        self.hijos = [None] * orden

    def esHoja(self):
        return all(hijo is None for hijo in self.hijos)

    def cantidadValores(self):
        return len(self.valores)

    def insertarValorOrdenado(self, valor):
        if valor in self.valores:
            return False
        self.valores.append(valor)
        self.valores.sort()
        return True

    def indiceHijoPara(self, valor):
        for i, v in enumerate(self.valores):
            if valor < v:
                return i
        return len(self.valores)

    def obtenerHijo(self, indice):
        return self.hijos[indice]

    def asignarHijo(self, indice, nodo):
        self.hijos[indice] = nodo


