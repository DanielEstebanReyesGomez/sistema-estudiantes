# Lista para almacenar estudiantes
estudiantes = []

# 1️⃣ Función para registrar estudiante
def registrar_estudiante():
    nombre = input("Ingrese el nombre del estudiante: ")

    # Validar edad
    while True:
        try:
            edad = int(input("Ingrese la edad: "))
            if edad > 0:
                break
            else:
                print("La edad debe ser mayor que 0.")
        except:
            print("Ingrese un número válido.")

    # Validar notas
    notas = []
    for i in range(1, 4):
        while True:
            try:
                nota = float(input(f"Ingrese nota {i}: "))
                if 0 <= nota <= 5:
                    notas.append(nota)
                    break
                else:
                    print("La nota debe estar entre 0 y 5.")
            except:
                print("Ingrese un número válido.")

    return nombre, edad, notas[0], notas[1], notas[2]


# 2️⃣ Función para calcular promedio
def calcular_promedio(n1, n2, n3):
    return (n1 + n2 + n3) / 3


# 3️⃣ Función para evaluar estado
def evaluar_estado(promedio):
    if promedio >= 4.0:
        return "Aprobado"
    elif promedio >= 3.0:
        return "En recuperación"
    else:
        return "Reprobado"


# 4️⃣ Menú principal
def main():
    while True:
        print("\n===== SISTEMA DE ESTUDIANTES =====")
        print("1. Registrar estudiante")
        print("2. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            nombre, edad, n1, n2, n3 = registrar_estudiante()

            promedio = calcular_promedio(n1, n2, n3)
            estado = evaluar_estado(promedio)

            # 🔥 Guardar toda la información del estudiante
            estudiantes.append({
                "nombre": nombre,
                "edad": edad,
                "notas": [n1, n2, n3],
                "promedio": promedio,
                "estado": estado
            })

            print(f"\nPromedio del estudiante: {promedio:.2f}")
            print(f"Estado académico: {estado}")

        elif opcion == "2":
            break
        else:
            print("Opción inválida.")

    # 📊 Resumen final
    print("\n===== RESUMEN FINAL =====")
    print(f"Total de estudiantes registrados: {len(estudiantes)}")

    if len(estudiantes) > 0:
        suma_promedios = sum(est["promedio"] for est in estudiantes)
        promedio_general = suma_promedios / len(estudiantes)
        print(f"Promedio general del grupo: {promedio_general:.2f}")

        # 🔥 Mostrar detalle de estudiantes (extra pro)
        print("\n--- Lista de estudiantes ---")
        for est in estudiantes:
            print(f"Nombre: {est['nombre']}")
            print(f"Edad: {est['edad']}")
            print(f"Notas: {est['notas']}")
            print(f"Promedio: {est['promedio']:.2f}")
            print(f"Estado: {est['estado']}")
            print("---------------------------")
    else:
        print("No se registraron estudiantes.")


# Ejecutar programa
main()