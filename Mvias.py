from NodoMvias import NodoMvias
class Mvias:
    
    def __init__(self, orden=3):
        if orden < 4:
            raise ValueError("El orden debe ser >= 4")
        self.orden = orden
        self.raiz = None

    def isVacio(self):
        return self.raiz is None

    def limpiarArbol(self):
        self.raiz = None

    def buscar(self, valor):
        return self._buscarRec(self.raiz, valor)

    def _buscarRec(self, nodo, valor):
        if nodo is None:
            return False
        # Búsqueda binaria lineal simple
        for v in nodo.valores:
            if valor == v:
                return True
            if valor < v:
                break
        indice = nodo.indiceHijoPara(valor)
        return self._buscarRec(nodo.obtenerHijo(indice), valor)

    def insertar(self, valor):
        if self.raiz is None:
            self.raiz = NodoMvias(self.orden)
            self.raiz.insertarValorOrdenado(valor)
            return
        self._insertarRec(self.raiz, valor)

    def _insertarRec(self, nodo, valor):
        if valor in nodo.valores:
            return
        if nodo.esHoja():
            if nodo.cantidadValores() < self.orden - 1:
                nodo.insertarValorOrdenado(valor)
                return
            # Nodo hoja lleno: descendemos creando un hijo si no existe
            idx = nodo.indiceHijoPara(valor)
            if nodo.obtenerHijo(idx) is None:
                nodo.asignarHijo(idx, NodoMvias(self.orden))
            self._insertarRec(nodo.obtenerHijo(idx), valor)
            return
        # Nodo interno
        idx = nodo.indiceHijoPara(valor)
        if nodo.obtenerHijo(idx) is None:
            nodo.asignarHijo(idx, NodoMvias(self.orden))
        self._insertarRec(nodo.obtenerHijo(idx), valor)

    def contarNodos(self):
        return self._contarRec(self.raiz)

    def _contarRec(self, nodo):
        if nodo is None:
            return 0
        total = 1
        for hijo in nodo.hijos:
            total += self._contarRec(hijo)
        return total

    def obtenerAltura(self):
        return self._alturaRec(self.raiz)

    def _alturaRec(self, nodo):
        if nodo is None:
            return 0
        if nodo.esHoja():
            return 1
        return 1 + max((self._alturaRec(h) for h in nodo.hijos if h is not None), default=0)

    def recorridoInOrden(self):
        resultado = []
        self._inOrdenRec(self.raiz, resultado)
        return resultado

    def _inOrdenRec(self, nodo, res):
        if nodo is None:
            return
        # Entre hijos i e i+1 se visita valor i
        for i, valor in enumerate(nodo.valores):
            self._inOrdenRec(nodo.hijos[i], res)
            res.append(valor)
        self._inOrdenRec(nodo.hijos[len(nodo.valores)], res)

    def recorridoPreOrden(self):
        resultado = []
        self._preOrdenRec(self.raiz, resultado)
        return resultado

    def _preOrdenRec(self, nodo, res):
        if nodo is None:
            return
        # Visita todas las claves del nodo, luego hijos
        res.extend(nodo.valores)
        for hijo in nodo.hijos:
            self._preOrdenRec(hijo, res)

    def recorridoPostOrden(self):
        resultado = []
        self._postOrdenRec(self.raiz, resultado)
        return resultado

    def _postOrdenRec(self, nodo, res):
        if nodo is None:
            return
        for hijo in nodo.hijos:
            self._postOrdenRec(hijo, res)
        res.extend(nodo.valores)

    def obtenerEstructuraVisual(self):
        if self.isVacio():
            return "Árbol M-vías vacío"
        return self._estructuraVisualMvias(self.raiz, 0)

    def _estructuraVisualMvias(self, nodo, nivel):
        if nodo is None:
            return ""
        
        indentacion = "  " * nivel
        resultado = ""
        # Crear las celdas con los valores del nodo
        if nodo.valores:
            celdas = [f"[{v}]" for v in nodo.valores]
            nodo_str = "─".join(celdas)
            resultado += f"{indentacion}┌─{nodo_str}─┐\n"

            # Mostrar los hijos recursivamente
            hijos_no_nulos = [hijo for hijo in nodo.hijos if hijo is not None]
            if hijos_no_nulos:
                # Flechas hacia los hijos
                flechas_str = "  ".join(["↓" for _ in hijos_no_nulos])
                resultado += f"{indentacion}│ {flechas_str} │\n"

                # Recorrer cada hijo
                for hijo in hijos_no_nulos:
                    resultado += self._estructuraVisualMvias(hijo, nivel + 1)
            else:
                resultado += f"{indentacion}└─────────────┘\n"
        else:
            resultado += f"{indentacion}[NODO VACÍO]\n"
        
        return resultado