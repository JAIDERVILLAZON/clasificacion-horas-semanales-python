# Problema 5: Registro de horas semanales y clasificación de jornada laboral

# 1. Crear una matriz (lista de listas) con 4 recursos (personas)
# Formato: [Nombre del recurso, Lunes, Martes, Miércoles, Jueves, Viernes]

matriz_horas = [
    ["Ana", 8, 8, 8, 8, 8],      # Total: 40 horas -> Horario estándar
    ["Carlos", 9, 9, 8, 9, 9],   # Total: 44 horas -> Sobretiempo
    ["Luisa", 7, 6, 8, 7, 6],    # Total: 34 horas -> Horario estándar
    ["Mateo", 10, 8, 8, 9, 7]    # Total: 42 horas -> Sobretiempo
]


# 2. Definir la función para calcular el total de horas y clasificar la jornada

def procesar_horas_semanales(matriz):
    print("=== REPORTE SEMANAL DE JORNADA LABORAL ===\n")

    # Recorrer cada fila (cada recurso/persona) de la matriz
    for recurso in matriz:
        nombre = recurso[0]          # El primer elemento (índice 0) es el nombre
        horas_dias = recurso[1:]     # Desde el índice 1 hasta el final son las horas de lunes a viernes

        # Sumar las horas trabajadas de lunes a viernes usando un ciclo for
        total_horas = 0
        for hora in horas_dias:
            total_horas = total_horas + hora

        # Clasificar la jornada según el total de horas semanales
        if total_horas > 40:
            clasificacion = "Sobretiempo"
        else:
            clasificacion = "Horario estándar"

        # Mostrar los resultados de la persona
        print(f"Recurso: {nombre}")
        print(f"Total de horas trabajadas: {total_horas}")
        print(f"Clasificación: {clasificacion}")
        print("-" * 40)


# 3. Llamar a la función pasando la matriz creada
procesar_horas_semanales(matriz_horas)