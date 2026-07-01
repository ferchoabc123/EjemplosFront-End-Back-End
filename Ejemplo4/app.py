from flask import Flask, render_template, request, jsonify
from validador import validar_whitelist

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/procesar_whitelist', methods=['POST'])
def procesar():
    datos_entrantes = request.get_json()
    
    es_valido, resultado = validar_whitelist(datos_entrantes)
    
    if es_valido:
        return jsonify({
            "valido": True,
            "mensaje": resultado[0]
        }), 200
    else:
        # Se detiene la inserción en base de datos inmediatamente
        return jsonify({
            "valido": False,
            "errores": resultado
        }), 403 # 403 Forbidden es un buen código HTTP para datos no permitidos

if __name__ == '__main__':
    app.run(debug=True, port=5000)