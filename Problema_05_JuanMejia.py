def calcular_jornada(matriz):
    print("\n========== REPORTE SEMANAL ==========")

    for trabajador in matriz:
        nombre = trabajador[0]

        # Calcular el total de horas
        total_horas = sum(trabajador[1:])

        # Clasificar la jornada
        if total_horas > 40:
            clasificacion = "Sobretiempo"
        else:
            clasificacion = "Horario estándar"

        # Mostrar resultados
        print(f"\nTrabajador: {nombre}")
        print(f"Total de horas: {total_horas}")
        print(f"Jornada laboral: {clasificacion}")

    print("\n=====================================")


# Crear matriz vacía
matriz = []

dias = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes"]

# Ingresar información de los trabajadores
for i in range(4):
    print(f"\n--- Trabajador {i + 1} ---")

    nombre = input("Ingrese el nombre del trabajador: ")

    trabajador = [nombre]

    # Ingresar las horas de cada día
    for dia in dias:
        horas = int(input(f"Horas trabajadas el {dia}: "))
        trabajador.append(horas)

    # Agregar el trabajador a la matriz
    matriz.append(trabajador)


# Calcular y mostrar los resultados
calcular_jornada(matriz)
