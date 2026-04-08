#                     Ejercicio 9
#                        MADB
# Sistema de validación de estudiante para examen final

# Ejercicio Final
# Datos del estudiante ingresados por el sistema
nombre_estudiante = "Mario Diaz"
promedio = 78
matricula_pagada = True
activo = True

# Datos institucionales
estudiante_registrado = nombre_estudiante
registro_oficial = nombre_estudiante # misma referencia
alumnos_autorizados = ["Mario Diaz","Carlos Mendez","Ana Ruiz"]

# validaciones
promedio_valido = promedio >= 75             # Comparación
estado_valido = matricula_pagada and activo  # Logicos
mismo_registro = estudiante_registrado is registro_oficial # Identidad
autorizado = nombre_estudiante in alumnos_autorizados      # Pertenecia

# Resultados
print("Promedio válido:", promedio_valido)
print("Estado de cuenta y activo:", estado_valido)
print("¿Es el mismo registro oficial?", mismo_registro)
print("¿Está en la lista de autorizados?", autorizado)

# Validaciones final cambinada
puede_presentar_examen = promedio_valido and estado_valido and mismo_registro and autorizado
print("¿Puede presentar el examen final?", puede_presentar_examen)