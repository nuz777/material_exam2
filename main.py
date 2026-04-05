from src.funtions import *

estudiantes = cargar_estudiante()


def mostrar_menu():

    print("----- Sistema de Estudiantes ----- ")
    print("1. agregar datos de estudiante ")
    print("2. Mostrar estudiantes ")
    print("3. Buscar estudiantes por nombre  ")
    print("4. Actualizar la informcacion de un estudiante")
    print("5. eliminar estudiante por ID ")
    print("--------------------------------------------------------")

while True:
    mostrar_menu()
    opcion = input("Eliga una opcion: ")

    try:

        if opcion == "1":  
            # Solicitar datos del estudiante
            id = int(input("ID del estudiante: "))
            nombre = input("Nombre del estudiante: " )
            edad = int(input("edad del estudiante: "))
            curso = input("Curso o programa: " )
            estado = input("Estado del eestudiante:" )
        
            agregado = agregar_estudiante(estudiantes, id, nombre, edad, curso, estado)
            if agregado:
                guardar_estudiantes(estudiantes)
                print(" estudiante agregado exitosamente ")
            else:
                print("Error al agregadr al cliente ")


        if opcion == "2":
            # Mostrar todos los estudiantes
            print("---- Lista de estudiantes --- ")
            mostrar_estudiantes(estudiantes)

        if opcion == "3":
            #Buscar estudiante por nombre
            nombre = input("ingrese el nombre del cliete a buscar: ")
            estudiante = buscar_estudiante(estudiantes, nombre)
            if estudiante:
                print(f"estudiante encontrado: ID {estudiante['id']}, Nombre: {estudiante['nombre']}, Edad: {estudiante['edad']}, Curso: {estudiante['curso']}, Estado: {estudiante['estado']} ")
            else:
                print("estudiante no encontrado")

        if opcion == "4":
            #actualizar estudiante
            id = int(input("Ingrese la ID del estudiante a actulizar: "))
            nombre = input("ingrese el nuevo nombre del cliente (enter para omitir): ")
            edad_input = input("Ingrese la nueva edad del clinte (enter para omitir): ")
            curso = input("Ingrese el nuevo  curso del estudiante (Enter para omitir )")
            estado = input("ingrese el nuevo estado del estudiante (enter para omitir): ")

            edad = int(edad_input) if edad_input else None

            actualizado = actualizar_estudiante(estudiantes, id, nombre if nombre else None, edad, curso if curso else None, estado if estado else None )
            if actualizado:
                guardar_estudiantes(estudiantes)
                print("Datos de estudiante actualizado exitosamente ")
            else:
                print("Error al actualizar datos del estudiante")

        elif opcion =="5":
            # Eliminar estudiante por ID 
            id = int(input("ingrese la ID del estudiante a eliminar: "))
            eliminado = eliminar_estudiante(estudiantes, id)
            if eliminado:
                guardar_estudiantes(estudiantes)
                print(" Estudiante eliminado ")
            else: 
                print("erro al eliminar el cliente. Cliente no encontrado")

    except ValueError:
        # Manejo de errores de entrada 
        print("Entrada no válida. Por favor, ingrese un número para las opciones y edades.")






            


