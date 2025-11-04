from ClaseNodo import ClaseNodo

class ArbolBinario:

    def __init__(self):
        self.raiz = None

    def insertar(self, valor):
        self.raiz = self._insertarRecursivo(self.raiz, valor)

    def _insertarRecursivo(self, raizAux, valor):
        if raizAux is None:
            return ClaseNodo(valor)
        else:
            if valor < raizAux.getValor():
                raizAux.setHijoIzquierdo(self._insertarRecursivo(raizAux.getHijoIzquierdo(), valor))
            else:
                raizAux.setHijoDerecho(self._insertarRecursivo(raizAux.getHijoDerecho(), valor))
            return raizAux

    def contarNodos(self):
        return self._contarNodosRecursivo(self.raiz)

    def _contarNodosRecursivo(self, raizAux):
        if raizAux is None:
            return 0
        return 1 + self._contarNodosRecursivo(raizAux.getHijoIzquierdo()) + self._contarNodosRecursivo(raizAux.getHijoDerecho())

    def isVacio(self):
        return self.raiz is None

    def eliminar(self, x):
        self.raiz = self.__eliminarRecursivo(self.raiz, x)

    def __eliminarRecursivo(self, nodoRaiz, x):
        if nodoRaiz is None:
            return None
        if x == nodoRaiz.getValor():
            return self.eliminarNodo(nodoRaiz)
        if x < nodoRaiz.getValor():
            nodoRaiz.setHijoIzquierdo(self.__eliminarRecursivo(nodoRaiz.getHijoIzquierdo(), x))
        else:
            nodoRaiz.setHijoDerecho(self.__eliminarRecursivo(nodoRaiz.getHijoDerecho(), x))
        return nodoRaiz

    def eliminarNodo(self, nodo):
        if nodo.verificarRaiz():
            return None
        if nodo.getHijoIzquierdo() is None and nodo.getHijoDerecho() is not None:
            return nodo.getHijoDerecho()
        if nodo.getHijoIzquierdo() is not None and nodo.getHijoDerecho() is None:
            return nodo.getHijoIzquierdo()
        nodoVerdeDato = self.__buscarSiguienteSucesor(nodo.getHijoDerecho())
        nodo.setValor(nodoVerdeDato)
        nodo.setHijoDerecho(self.__eliminarRecursivo(nodo.getHijoDerecho(), nodoVerdeDato))
        return nodo

    def __buscarSiguienteSucesor(self, nodoDerecho):
        while nodoDerecho.getHijoIzquierdo() is not None:
            nodoDerecho = nodoDerecho.getHijoIzquierdo()
        return nodoDerecho.getValor()

    # Métodos de recorrido
    def recorridoInOrden(self):
        resultado = []
        self._inOrdenRecursivo(self.raiz, resultado)
        return resultado

    def _inOrdenRecursivo(self, nodo, resultado):
        if nodo is not None:
            self._inOrdenRecursivo(nodo.getHijoIzquierdo(), resultado)
            resultado.append(nodo.getValor())
            self._inOrdenRecursivo(nodo.getHijoDerecho(), resultado)

    def recorridoPreOrden(self):
        resultado = []
        self._preOrdenRecursivo(self.raiz, resultado)
        return resultado

    def _preOrdenRecursivo(self, nodo, resultado):
        if nodo is not None:
            resultado.append(nodo.getValor())
            self._preOrdenRecursivo(nodo.getHijoIzquierdo(), resultado)
            self._preOrdenRecursivo(nodo.getHijoDerecho(), resultado)

    def recorridoPostOrden(self):
        resultado = []
        self._postOrdenRecursivo(self.raiz, resultado)
        return resultado

    def _postOrdenRecursivo(self, nodo, resultado):
        if nodo is not None:
            self._postOrdenRecursivo(nodo.getHijoIzquierdo(), resultado)
            self._postOrdenRecursivo(nodo.getHijoDerecho(), resultado)
            resultado.append(nodo.getValor())

    def buscar(self, valor):
        return self._buscarRecursivo(self.raiz, valor)

    def _buscarRecursivo(self, nodo, valor):
        if nodo is None:
            return False
        if valor == nodo.getValor():
            return True
        elif valor < nodo.getValor():
            return self._buscarRecursivo(nodo.getHijoIzquierdo(), valor)
        else:
            return self._buscarRecursivo(nodo.getHijoDerecho(), valor)

    def obtenerAltura(self):
        return self._obtenerAlturaRecursiva(self.raiz)

    def _obtenerAlturaRecursiva(self, nodo):
        if nodo is None:
            return 0
        alturaIzq = self._obtenerAlturaRecursiva(nodo.getHijoIzquierdo())
        alturaDer = self._obtenerAlturaRecursiva(nodo.getHijoDerecho())
        return 1 + max(alturaIzq, alturaDer)

    def limpiarArbol(self):
        self.raiz = None

    def obtenerEstructuraVisual(self, nodo=None):
        if nodo is None:
            nodo = self.raiz
        if nodo is None:
            return "Árbol vacío"
        return self._estructuraVisualRecursiva(nodo, "", True)


    def _estructuraVisualRecursiva(self, nodo, prefijo, esUltimo):
        if nodo is None:
            return ""
        
        resultado = prefijo + ("└── " if esUltimo else "├── ") + str(nodo.getValor()) + "\n"
        
        hijos = []
        if nodo.getHijoIzquierdo() is not None:
            hijos.append(("izq", nodo.getHijoIzquierdo()))
        if nodo.getHijoDerecho() is not None:
            hijos.append(("der", nodo.getHijoDerecho()))
        
        for i, (tipo, hijo) in enumerate(hijos):
            esUltimoHijo = i == len(hijos) - 1
            nuevoPrefijo = prefijo + ("    " if esUltimo else "│   ")
            resultado += self._estructuraVisualRecursiva(hijo, nuevoPrefijo, esUltimoHijo)
        
        return resultado
    
    def son_espejos(self, nodo1, nodo2):
        if nodo1 is None and nodo2 is None:
            return True
        if nodo1 is None or nodo2 is None:
            return False
        return (  # Solo estructura, no valores
        self.son_espejos(nodo1.hijoIzquierdo, nodo2.hijoDerecho) and
        self.son_espejos(nodo1.hijoDerecho, nodo2.hijoIzquierdo)
    )

    def contar_nodos_espejo(self):
        if self.raiz is None:
            return 0, {}

        niveles = {}  # Diccionario: nivel -> cantidad de nodos espejo

        def contar_rec(nodo, nivel=1):
            if nodo is None:
                return 0
            contador = 0
            # No contar la raíz
            if nivel > 1 and self.son_espejos(nodo.hijoIzquierdo, nodo.hijoDerecho):
                contador += 1
                niveles[nivel] = niveles.get(nivel, 0) + 1
            contador += contar_rec(nodo.hijoIzquierdo, nivel + 1)
            contador += contar_rec(nodo.hijoDerecho, nivel + 1)
            return contador

        total = contar_rec(self.raiz)
        return total, niveles
    
    def generar_espejo(self):
        def espejo_rec(nodo):
            if nodo is None:
                return None
            nuevo = ClaseNodo(nodo.getValor())
            nuevo.setHijoIzquierdo(espejo_rec(nodo.getHijoDerecho()))
            nuevo.setHijoDerecho(espejo_rec(nodo.getHijoIzquierdo()))
            return nuevo
        return espejo_rec(self.raiz)

    def cargar_ejemplo(self):
        self.limpiarArbol()
        for valor in [100, 50, 150, 25, 75, 125, 175]:
            self.insertar(valor)

    def es_espejo_completo(self):
        if self.raiz is None:
            return False
        return self.son_espejos(self.raiz.hijoIzquierdo, self.raiz.hijoDerecho)

    def niveles_nodos_espejo(self, nodo=None, nivel=1, niveles=None):
        if niveles is None:
            niveles = {}

        # Si no se pasa nodo, empieza desde la raíz pero no se cuenta la raíz
        if nodo is None:
            nodo = self.raiz
            if nodo is None:
                return niveles
            # Inicia recursión en hijos, nivel 1 = hijos de la raíz
            if nodo.hijoIzquierdo:
                self.niveles_nodos_espejo(nodo.hijoIzquierdo, nivel, niveles)
            if nodo.hijoDerecho:
                self.niveles_nodos_espejo(nodo.hijoDerecho, nivel, niveles)
            return niveles

        # Cuenta si los hijos del nodo son espejos
        if self.son_espejos(nodo.hijoIzquierdo, nodo.hijoDerecho):
            niveles[nivel] = niveles.get(nivel, 0) + 1

        # Recursión en hijos, subiendo un nivel
        if nodo.hijoIzquierdo:
            self.niveles_nodos_espejo(nodo.hijoIzquierdo, nivel + 1, niveles)
        if nodo.hijoDerecho:
            self.niveles_nodos_espejo(nodo.hijoDerecho, nivel + 1, niveles)

        return niveles



if __name__ == "__main__":
    arbol1 = ArbolBinario()
    arbol1.insertar(100)
    arbol1.insertar(90)
    arbol1.insertar(120)
    arbol1.insertar(70)
    arbol1.insertar(75)
    arbol1.insertar(130)
    arbol1.insertar(200)
    
    print("Cantidad de nodos:", arbol1.contarNodos())
    print("InOrden:", arbol1.recorridoInOrden())
    print("PreOrden:", arbol1.recorridoPreOrden())
    print("PostOrden:", arbol1.recorridoPostOrden())
    print("Altura:", arbol1.obtenerAltura())