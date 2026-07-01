import os

# Definimos de forma absoluta cuál es la única carpeta permitida en todo el servidor
# os.path.abspath convierte la ruta relativa en la ruta real del sistema operativo
CARPETA_SEGURA = os.path.abspath("./archivos_pacientes")

def validar_y_sanear_ruta(archivo_solicitado):
    """
    Recibe el nombre del archivo solicitado por el cliente.
    Normaliza la ruta y verifica que no intente escapar de la CARPETA_SEGURA.
    """
    errores = []

    if not isinstance(archivo_solicitado, str) or not archivo_solicitado:
        return False, ["Nombre de archivo inválido o ausente."]

    # 1. CONSTRUCCIÓN DE LA RUTA
    # Unimos la carpeta segura con el input del usuario. 
    # En este punto, si el usuario envió "../../etc/passwd", 
    # la ruta se vería como: /ruta/segura/../../etc/passwd
    ruta_construida = os.path.join(CARPETA_SEGURA, archivo_solicitado)

    # 2. NORMALIZACIÓN (La magia contra el Path Traversal)
    # abspath procesa y elimina matemáticamente los "../". 
    # Siguiendo el ejemplo anterior, la ruta se transformaría en: /etc/passwd
    ruta_normalizada = os.path.abspath(ruta_construida)

    # 3. SANEAMIENTO / VERIFICACIÓN ESTRICTA
    # Comparamos si la ruta resultante sigue teniendo como raíz nuestra CARPETA_SEGURA
    # Utilizamos os.path.commonpath para evitar trucos de nombres de carpetas similares
    if os.path.commonpath([CARPETA_SEGURA]) != os.path.commonpath([CARPETA_SEGURA, ruta_normalizada]):
        errores.append("ALERTA CRÍTICA: Intento de Directory Traversal detectado y bloqueado.")
        return False, errores

    # 4. VERIFICACIÓN ADICIONAL DE EXISTENCIA (Opcional pero recomendado)
    if not os.path.exists(ruta_normalizada):
        errores.append("El archivo solicitado no existe en el registro.")
        return False, errores

    # Si pasa todas las pruebas, devolvemos la ruta ya normalizada y segura
    return True, ruta_normalizada