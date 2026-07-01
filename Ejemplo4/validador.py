import re

# ==========================================
# 1. DEFINICIÓN ESTRICTA DE LISTAS BLANCAS
# ==========================================
# Si un valor no está exactamente en este conjunto, es rechazado automáticamente.
# No importa si es código SQL, un script o un error ortográfico.
TIPOS_SANGRE_PERMITIDOS = {"A+", "A-", "B+", "B-", "O+", "O-", "AB+", "AB-"}

# Lista blanca basada en formato (Solo letras específicas, guión, y números)
# Explicación: 
# ^       -> Inicio de la cadena
# PAC-    -> Texto literal exacto
# \d{4}   -> Exactamente 4 números
# $       -> Fin de la cadena (evita que agreguen código extra al final)
PATRON_ID_PACIENTE = re.compile(r"^PAC-\d{4}$")

def validar_whitelist(datos):
    """
    Evalúa que los datos de entrada pertenezcan a las listas blancas permitidas.
    """
    errores = []

    if 'id_paciente' not in datos or 'tipo_sangre' not in datos:
        return False, ["Faltan datos obligatorios."]

    id_paciente = datos['id_paciente']
    tipo_sangre = datos['tipo_sangre']

    # ==========================================
    # 2. APLICACIÓN DE LA LISTA BLANCA (VALORES)
    # ==========================================
    # Comprobación de Pertenencia (Membership Testing)
    if tipo_sangre not in TIPOS_SANGRE_PERMITIDOS:
        errores.append(f"El grupo sanguíneo '{tipo_sangre}' no es un valor médico válido.")

    # ==========================================
    # 3. APLICACIÓN DE LA LISTA BLANCA (PATRONES)
    # ==========================================
    # Verificación estricta de estructura
    if not isinstance(id_paciente, str) or not PATRON_ID_PACIENTE.match(id_paciente):
        errores.append("El ID de paciente no cumple con el formato institucional estricto.")

    # 4. VERDICTO FINAL
    if len(errores) == 0:
        return True, ["Los datos cumplen estrictamente con la lista blanca. Son seguros."]
    else:
        return False, errores