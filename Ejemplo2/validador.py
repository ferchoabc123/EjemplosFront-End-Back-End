def validar_longitudes(datos):
    """
    Analiza un diccionario de datos y verifica que ninguna cadena 
    rompa los límites mínimos y máximos de almacenamiento establecidos.
    """
    errores = []

    # 1. Verificar que los campos requeridos estén presentes en la petición
    if 'usuario' not in datos or 'comentario' not in datos:
        return False, ["Petición maliciosa: Faltan campos obligatorios."]

    usuario = datos['usuario']
    comentario = datos['comentario']

    # 2. Forzar que los tipos de datos sean cadenas de texto (evita inyecciones de objetos)
    if not isinstance(usuario, str) or not isinstance(comentario, str):
        return False, ["Tipo de dato inválido detectado."]

    # 3. VALIDACIÓN DEL USUARIO (Mínimo 4, Máximo 12)
    # len() en Python cuenta los caracteres exactos de forma segura
    longitud_usuario = len(usuario)
    if longitud_usuario < 4:
        errores.append(f"El usuario es demasiado corto. Mínimo 4, enviaste: {longitud_usuario}")
    if longitud_usuario > 12:
        errores.append(f"El usuario excede el límite seguro. Máximo 12, enviaste: {longitud_usuario}")

    # 4. VALIDACIÓN DEL COMENTARIO (Máximo 150)
    longitud_comentario = len(comentario)
    if longitud_comentario > 150:
        errores.append(f"El comentario excede la capacidad de la base de datos. Máximo 150, enviaste: {longitud_comentario}")

    # 5. VERDICTO FINAL
    if len(errores) == 0:
        return True, ["Validación de longitud correcta de acuerdo a OWASP."]
    else:
        return False, errores