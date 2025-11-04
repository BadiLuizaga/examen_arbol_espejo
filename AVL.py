from ClaseNodo import ClaseNodo
from ArbolBinario import ArbolBinario

class AVL(ArbolBinario):
    LIMITE_MAXIMO = 1

    def insertar(self, valor):
        self.raiz = self._insertarRecursivo(self.raiz, valor)

    def _insertarRecursivo(self, nodo, valor):
        if nodo is None:
            return ClaseNodo(valor)

        if valor < nodo.getValor():
            nodo.setHijoIzquierdo(self._insertarRecursivo(nodo.getHijoIzquierdo(), valor))
        elif valor > nodo.getValor():
            nodo.setHijoDerecho(self._insertarRecursivo(nodo.getHijoDerecho(), valor))
        else:
            raise ValueError("El dato ya existe en el árbol")

        return self._balancear(nodo)

    def _balancear(self, nodo):
        if nodo is None:
            return nodo

        factorBalance = self._obtenerFactorBalance(nodo)

        # Caso 1: Desbalance Izquierda-Izquierda
        if factorBalance > self.LIMITE_MAXIMO and self._obtenerFactorBalance(nodo.getHijoIzquierdo()) >= 0:
            return self._rotacionDerecha(nodo)

        # Caso 2: Desbalance Derecha-Derecha
        if factorBalance < -self.LIMITE_MAXIMO and self._obtenerFactorBalance(nodo.getHijoDerecho()) <= 0:
            return self._rotacionIzquierda(nodo)

        # Caso 3: Desbalance Izquierda-Derecha
        if factorBalance > self.LIMITE_MAXIMO and self._obtenerFactorBalance(nodo.getHijoIzquierdo()) < 0:
            nodo.setHijoIzquierdo(self._rotacionIzquierda(nodo.getHijoIzquierdo()))
            return self._rotacionDerecha(nodo)

        # Caso 4: Desbalance Derecha-Izquierda
        if factorBalance < -self.LIMITE_MAXIMO and self._obtenerFactorBalance(nodo.getHijoDerecho()) > 0:
            nodo.setHijoDerecho(self._rotacionDerecha(nodo.getHijoDerecho()))
            return self._rotacionIzquierda(nodo)

        return nodo

    def _obtenerFactorBalance(self, nodo):
        if nodo is None:
            return 0
        return self._obtenerAlturaRecursiva(nodo.getHijoIzquierdo()) - self._obtenerAlturaRecursiva(nodo.getHijoDerecho())

    def _rotacionDerecha(self, nodo):
        hijoIzq = nodo.getHijoIzquierdo()
        nodo.setHijoIzquierdo(hijoIzq.getHijoDerecho())
        hijoIzq.setHijoDerecho(nodo)
        return hijoIzq

    def _rotacionIzquierda(self, nodo):
        hijoDer = nodo.getHijoDerecho()
        nodo.setHijoDerecho(hijoDer.getHijoIzquierdo())
        hijoDer.setHijoIzquierdo(nodo)
        return hijoDer


if __name__ == "__main__":
    avl = AVL()
    datos = [30, 10, 20]
    for d in datos:
        avl.insertar(d)

    print("Recorrido inOrden (AVL balanceado):", avl.inorden_recursivo())
    print("Recorrido posOrden (AVL balanceado):", avl.preorden_recursivo())
    print("Recorrido preOrden (AVL balanceado):", avl.postorden_recursivo())
    print("Altura del AVL:", avl.altura_recursiva())
    avl.eliminar(20)
    print("Recorrido inOrden después de eliminar 20:", avl.inorden_recursivo())