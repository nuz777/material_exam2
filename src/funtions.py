import json


def agregar_estudiante(estudiantes, id, nombre, edad, curso, estado):
    """Agrega un estudiante a la lista de estudiantes"""
    estudiante ={
        "id": id,
        "nombre": nombre,
        "edad": edad,
        "curso": curso,
        "estado": estado
    }
    estudiantes.append(estudiante)
    return True


def mostrar_estudiantes(estudiantes):
    if not estudiantes:
        print("no hay clientes registrados")
        return
    
    for estudiante in estudiantes:
        print(f"ID: {estudiante['id']}, Nombre: {estudiante['nombre']}, Edad: {estudiante['edad']}, Curso: {estudiante['curso']}, Estado: {estudiante['estado']} ")

def buscar_estudiante(estudiantes, nombre):
    """Busca el estudiante por nombre"""
    for estudiante in estudiantes:
        if estudiante ['nombre'].lower() == nombre.lower():
            return estudiante
    return None


def actualizar_estudiante(estudiantes, id, nombre= None, edad= None, curso = None, estado= None):
    for estudiante in estudiantes:
        if estudiante['id'] == id:
            if nombre is not None:
                estudiante['nombre'] = nombre
            if edad is not None:
                estudiante['edad'] = edad
            if curso is not None:
                estudiante['curso'] = curso
            if estado is not None:
                estudiante['estado'] = estado
            return True
    return False

def eliminar_estudiante(estudiantes, id):
    for estudiante in estudiantes:
        if estudiante['id'] == id:
            estudiantes.remove(estudiante)
            return True
    return False

def guardar_estudiantes(estudiantes, archivo="estudiantes.json"):
    with open(archivo, "w") as f:
        json.dump(estudiantes, f, indent=4)


def cargar_estudiante(archivo = "estudiantes.json"):
    try:
        with open(archivo, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return []
