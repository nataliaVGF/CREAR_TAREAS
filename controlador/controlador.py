from modelo.modelo import Create_tarea, READ_tarea, Update_tarea, Delete_tareas
from flask import jsonify, request


##controlador=convierte mi logica de base de datos(modelo) en listas json para poder usar los datos para decidir que responder segun la logica
def lista_tareas():
    lista_tareas=READ_tarea()
    lista_tabla_tareas=[]
    for t in lista_tareas:
        lista_tabla_tareas.append(
            {
                "id":t[0],
                "titulo": t[1],
                "descripcion": t[2],
                "estado": t[3]
            }
        )
    return jsonify(lista_tabla_tareas)
  
  
    
def crear_tarea_controlador(): # <--- ESTE ES EL NOMBRE QUE BUSCA APP.PY
    datos = request.get_json()
    # Aquí llamamos a la función que está en modelo.py
    resultado = Create_tarea(datos.get('titulo'),datos.get('descripcion'),datos.get('estado'))
    if resultado:
        return jsonify({"mensaje": "¡Creada!"}), 201
    return jsonify({"mensaje": "Error en la base de datos"}), 500
    
    
    
def actualizar_tarea(id_tarea):
    datos=request.get_json()
    resultado=Update_tarea(
        id_tarea,
        datos.get('titulo'),
        datos.get('descripcion'),
        datos.get('estado')
    )
    if resultado:
        return jsonify({"mensaje": f"Tarea {id_tarea} actualizada correctamente"}), 200
    return jsonify({"mensaje": "No se pudo actualizar la tarea"}), 500
    
def eliminar_tarea(id_tarea):
    resultado=Delete_tareas(
        id_tarea
    )
    if resultado:
        return jsonify({"smensaje": f"Tarea {id_tarea} eliminada"}), 200
    return jsonify({"mensaje": "Error al eliminar"}), 500