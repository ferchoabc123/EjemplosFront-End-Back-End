from flask import Flask, render_template, request, jsonify
from validador import validar_y_sanear_ruta

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/descargar', methods=['POST'])
def descargar_archivo():
    datos_entrantes = request.get_json()
    
    # Extraemos el nombre del archivo del JSON (si no existe, devolvemos un string vacío)
    archivo_solicitado = datos_entrantes.get('archivo', '')
    
    # Pasamos el dato crudo por nuestro sistema de normalización
    es_seguro, resultado = validar_y_sanear_ruta(archivo_solicitado)
    
    if es_seguro:
        # Aquí normalmente usarías send_file() de Flask para enviar el archivo,
        # pero para este ejemplo solo devolveremos la ruta segura que el sistema validó.
        ruta_final = resultado
        return jsonify({
            "seguro": True,
            "mensaje": f"Archivo validado correctamente. Ruta interna resuelta a:\n{ruta_final}"
        }), 200
    else:
        # Bloqueo inmediato si detecta anomalías
        return jsonify({
            "seguro": False,
            "errores": resultado
        }), 403 

if __name__ == '__main__':
    app.run(debug=True, port=5000)