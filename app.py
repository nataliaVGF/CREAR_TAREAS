from flask import Flask
from controlador.controlador import lista_tareas, crear_tarea_controlador,actualizar_tarea as act_logica, eliminar_tarea as elim_logica
app=Flask(__name__)


@app.route('/ver_tareas', methods=['GET'])
def obtener():
   return  lista_tareas()

@app.route('/crear_tarea',methods=['POST'])
def crear():
    return crear_tarea_controlador()

@app.route('/actualizar_tarea/<int:id_tarea>', methods=['PUT'])
def actualizar(id_tarea):
    return act_logica(id_tarea)
    

@app.route('/eliminar_tarea/<int:id_tarea>',methods=['DELETE'])
def eliminar(id_tarea):
    return elim_logica(id_tarea)
   

if __name__=='__main__':
    app.run(debug=True)