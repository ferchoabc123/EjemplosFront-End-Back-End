from flask import Flask, render_template, request, jsonify
# Importamos la lógica de verificación del archivo validador.py
from validador import validar_longitudes

app = Flask(__name__)

@app.route('/')
def index():
    """Ruta raíz: Carga y lee el archivo HTML desde la carpeta templates"""
    return render_template('index.html')

@app.route('/procesar_longitud', methods=['POST'])
def procesar_longitud():
    """
    Ruta de procesamiento: Recibe los datos capturados en el frontend.
    Incluso si un atacante modifica el HTML para enviar textos gigantescos,
    esta ruta los atrapará usando el validador de Python.
    """
    # Extrae el cuerpo de la solicitud HTTP en formato JSON
    datos_entrantes = request.get_json()
    
    # Ejecutamos el motor de validación segura de longitudes
    es_valido, resultado = validar_longitudes(datos_entrantes)
    
    if es_valido:
        # Si todo es correcto, responde un código HTTP 200 (OK)
        return jsonify({
            "valido": True,
            "mensaje": resultado[0]
        }), 200
    else:
        # Si hay anomalías de longitud, responde falso acompañado de la lista de infracciones
        return jsonify({
            "valido": False,
            "errores": resultado
        }), 400 # Código HTTP 400 Bad Request debido a datos fuera de límites

if __name__ == '__main__':
    # Ejecuta el servidor en el puerto 5000 con reinicio automático al guardar cambios
    app.run(debug=True, port=5000)