import re

def validar_datos_entrada(datos):
    """
    Función que recibe un diccionario simulando un JSON enviado por el cliente.
    Aplica las reglas de validación de formato y tipo de OWASP.
    """
    errores = []

    # 1. VALIDACIÓN DE PRESENCIA Y TIPO BASE
    # Aseguramos que los datos esperados existan en el payload
    if 'correo' not in datos or 'edad' not in datos:
        return False, ["Faltan campos obligatorios (correo o edad)."]

    correo = datos['correo']
    edad_raw = datos['edad'] # Se recibe crudo, podría ser un string malicioso

    # 2. VALIDACIÓN DE FORMATO (Correo Electrónico)
    # OWASP recomienda usar un "Allow-list" (Lista blanca). Solo permitimos
    # caracteres que coincidan estrictamente con un formato válido.
    patron_correo = re.compile(r"^[^\s@]+@[^\s@]+\.[^\s@]+$")
    
    # Comprobamos que sea de tipo string y cumpla el formato regex
    if not isinstance(correo, str) or not patron_correo.match(correo):
        errores.append("El formato del correo electrónico es inválido.")

    # 3. VALIDACIÓN DE TIPO Y LÍMITES (Edad)
    # Protege contra Type Confusion e Inyecciones asegurando que sea un número entero
    try:
        # Intentamos forzar (cast) el dato a un entero. 
        # Si envían código SQL o letras, esto fallará y caerá en el 'except'.
        edad = int(edad_raw)
        
        # Validación de límites lógicos (Boundary Checking)
        if edad <= 0 or edad > 120:
            errores.append("La edad debe ser un valor numérico entre 1 y 120.")
            
    except ValueError:
        # Capturamos el error si 'edad_raw' no se pudo convertir a entero
        errores.append("El tipo de dato de la edad es inválido. Debe ser un número entero.")

    # 4. RESOLUCIÓN DE LA VALIDACIÓN
    # Si la lista de errores está vacía, la validación fue exitosa.
    if len(errores) == 0:
        return True, "Datos validados correctamente. Listos para procesar o guardar en BD."
    else:
        return False, errores

# ==========================================
# PRUEBAS DE EJECUCIÓN (SIMULACIÓN DE CASOS)
# ==========================================
if __name__ == "__main__":
    print("--- INICIANDO PRUEBAS DE SEGURIDAD ---")

    # Caso 1: Datos perfectos
    payload_valido = {"correo": "usuario@empresa.com", "edad": "25"}
    exito, msj = validar_datos_entrada(payload_valido)
    print(f"\nCaso 1 (Válido): {msj}")

    # Caso 2: Formato de correo incorrecto e intento de inyección en la edad
    payload_ataque = {"correo": "usuario(at)empresa.com", "edad": "25 OR 1=1"}
    exito, msj = validar_datos_entrada(payload_ataque)
    print(f"\nCaso 2 (Ataque SQLi en edad y correo malo): {msj}")

    # Caso 3: Tipo de dato incorrecto (enviando un booleano en lugar de texto)
    payload_tipo_incorrecto = {"correo": True, "edad": 150}
    exito, msj = validar_datos_entrada(payload_tipo_incorrecto)
    print(f"\nCaso 3 (Tipos incorrectos y límites excedidos): {msj}")