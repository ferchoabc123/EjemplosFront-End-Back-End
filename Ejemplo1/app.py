from flask import Flask, render_template, request, jsonify
# Importamos la función que creaste en el otro archivo
from Ejemplo1.validador import validar_datos_entrada 

app = Flask(__name__)

# Ruta 1: Cuando el usuario entra a la página principal
@app.route('/')
def inicio():
    # Así es como Python "lee" y envía tu HTML al navegador
    return render_template('index.html') 

# Ruta 2: Cuando el formulario de HTML envía los datos
@app.route('/procesar', methods=['POST'])
def procesar_datos():
    # Recibimos los datos en formato JSON desde el HTML
    datos_recibidos = request.json 
    
    # Pasamos los datos por tu validador OWASP
    exito, mensaje = validar_datos_entrada(datos_recibidos)
    
    # Devolvemos la respuesta al navegador
    return jsonify({
        "validacion_exitosa": exito,
        "detalle": mensaje
    })

if __name__ == '__main__':
    # Arrancamos el servidor en modo desarrollo
    app.run(debug=True, port=5000)