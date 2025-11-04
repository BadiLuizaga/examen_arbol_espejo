from flask import Flask, render_template, request
from ArbolBinario import ArbolBinario

app = Flask(__name__)

# Crear una sola instancia global del árbol
arbol = ArbolBinario()

@app.route('/')
def index():
    inorden = arbol.recorridoInOrden()
    estructura = arbol.obtenerEstructuraVisual()
    return render_template('index.html', mensaje="", inorden=inorden, estructura=estructura)

@app.route('/insertar', methods=['POST'])
def insertar():
    try:
        valor = int(request.form['valor'])
        arbol.insertar(valor)
        mensaje = f"Valor {valor} insertado correctamente."
    except Exception as e:
        mensaje = f"Error al insertar: {e}"

    return render_template(
        'index.html',
        mensaje=mensaje,
        inorden=arbol.recorridoInOrden(),
        estructura=arbol.obtenerEstructuraVisual()
    )

@app.route('/eliminar', methods=['POST'])
def eliminar():
    try:
        valor = int(request.form['valor'])
        arbol.eliminar(valor)
        mensaje = f"Valor {valor} eliminado correctamente."
    except Exception as e:
        mensaje = f"Error al eliminar: {e}"

    return render_template(
        'index.html',
        mensaje=mensaje,
        inorden=arbol.recorridoInOrden(),
        estructura=arbol.obtenerEstructuraVisual()
    )

@app.route('/generar_arbol', methods=['GET'])
def generar_arbol():
    try:
        arbol.cargar_ejemplo()

        es_espejo = arbol.es_espejo_completo()
        mensaje_espejo = "El árbol es espejo." if es_espejo else "El árbol NO es espejo."

        cantidad_nodos_espejos, niveles = arbol.contar_nodos_espejo()

        if niveles:
            mensaje_niveles = "\n".join([f"Nivel {k}: {v} nodo(s) espejo" for k, v in sorted(niveles.items())])
        else:
            mensaje_niveles = "No hay nodos espejos en el árbol."

        mensaje_final = (
            f"{mensaje_espejo}\n"
            f"La cantidad de nodos que son espejos es: {cantidad_nodos_espejos}\n"
            f"Niveles con nodos espejo:\n{mensaje_niveles}"
        )

        # Obtener recorrido y estructura del árbol
        inorden = arbol.recorridoInOrden()
        estructura = arbol.obtenerEstructuraVisual()

    except Exception as e:
        mensaje_final = f"Error al generar árbol: {e}"
        inorden = []
        estructura = "Árbol no disponible"

    return render_template(
        'index.html',
        mensaje=mensaje_final,
        inorden=inorden,
        estructura=estructura
    )


@app.route('/mostrar_datos', methods=['GET'])
def mostrar_datos():
    try:
        # Contar nodos espejos y obtener niveles
        cantidad, niveles = arbol.contar_nodos_espejo()
        
        # Verificar si el árbol completo es espejo
        es_completo = arbol.es_espejo_completo()
        mensaje = f"El árbol {'sí' if es_completo else 'NO'} es espejo.\n"
        mensaje += f"La cantidad de nodos que son espejos es: {cantidad}\n"
        mensaje += f"Niveles con nodos espejo: {len(niveles)}\n"
        for nivel, cant in sorted(niveles.items()):
            mensaje += f"Nivel {nivel}: {cant} nodo(s) espejo\n"
    except Exception as e:
        mensaje = f"Error al mostrar datos: {e}"

    return render_template(
        'index.html',
        mensaje=mensaje,
        inorden=arbol.recorridoInOrden(),
        estructura=arbol.obtenerEstructuraVisual()
    )

@app.route('/nodos_espejo', methods=['GET'])
def nodos_espejo():
    arbol.cargar_ejemplo()
    espejo_raiz = arbol.generar_espejo() 
    estructura_original = arbol.obtenerEstructuraVisual()
    estructura_espejo = arbol.obtenerEstructuraVisual(espejo_raiz)
    mensaje = "Árbol de ejemplo cargado. Se generó su espejo."
    return render_template('index.html', mensaje=mensaje,
                           estructura=f"Árbol Original:\n{estructura_original}\n\nÁrbol Espejo:\n{estructura_espejo}")


@app.route('/espejo', methods=['GET'])
def espejo():
    espejo_raiz = arbol.generar_espejo()
    estructura = arbol.obtenerEstructuraVisual(espejo_raiz)
    return render_template('index.html', mensaje="Árbol espejo generado", estructura=estructura)

@app.route('/verificar_espejo', methods=['GET'])
def verificar_espejo():
    es_espejo = arbol.es_espejo_completo()
    mensaje = "El árbol es espejo." if es_espejo else "El árbol NO es espejo."
    return render_template(
        'index.html',
        mensaje=mensaje,
        inorden=arbol.recorridoInOrden(),
        estructura=arbol.obtenerEstructuraVisual()
    )

@app.route('/contar_nodos_espejo', methods=['GET'])
def contar_nodos_espejo():
    try:
        total, niveles, total_niveles = arbol.contar_nodos_espejo()
        mensaje = f"La cantidad de nodos que son espejos es: {total}\n"
        mensaje += f"Niveles con nodos espejo: {total_niveles}\n"
        for nivel, cant in sorted(niveles.items()):
            mensaje += f"Nivel {nivel}: {cant} nodo(s) espejo\n"
    except Exception as e:
        mensaje = f"Error al contar nodos espejos: {e}"

    return render_template(
        'index.html',
        mensaje=mensaje,
        inorden=arbol.recorridoInOrden(),
        estructura=arbol.obtenerEstructuraVisual()
    )

@app.route('/niveles_nodos_espejo', methods=['GET'])
def mostrar_niveles_nodos_espejo():
    try:
        niveles = arbol.niveles_nodos_espejo()
        if niveles:
            mensaje = "Nodos espejos por nivel:\n" + "\n".join([f"Nivel {k}: {v} nodo(s) espejo" for k, v in niveles.items()])
        else:
            mensaje = "No hay nodos espejos en el árbol."
    except Exception as e:
        mensaje = f"Error al calcular niveles: {e}"

    return render_template(
        'index.html',
        mensaje=mensaje,
        inorden=arbol.recorridoInOrden(),
        estructura=arbol.obtenerEstructuraVisual()
    )


@app.route('/buscar', methods=['POST'])
def buscar():
    try:
        valor = int(request.form['valor'])
        encontrado = arbol.buscar(valor)
        mensaje = f"El valor {valor} {'sí está' if encontrado else 'no está'} en el árbol."
    except Exception as e:
        mensaje = f"Error al buscar: {e}"

    return render_template(
        'index.html',
        mensaje=mensaje,
        inorden=arbol.recorridoInOrden(),
        estructura=arbol.obtenerEstructuraVisual()
    )

if __name__ == '__main__':
    app.run(debug=True)
