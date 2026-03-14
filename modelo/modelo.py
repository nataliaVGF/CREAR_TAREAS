from database.conexion import conexion


# Insertar tarea
def Create_tarea(titulo, descripcion, estado):
    conn = conexion()
    try:
        with conn.cursor() as cur:
            cur.execute(
                'INSERT INTO tareas (titulo, descripcion, estado) VALUES (%s, %s, %s)',
                [titulo, descripcion, estado]
            )
            conn.commit()
            return True
    except Exception as e:
        print(f"Error al insertar: {e}")
        return False
    finally:
        conn.close()


# Obtener todas las tareas
def READ_tarea():
    conn = conexion()
    try:
        with conn.cursor() as cur:
            cur.execute('SELECT * FROM tareas')
            return cur.fetchall()   # devuelve lista de tuplas
    finally:
        conn.close()


# Actualizar tarea
def Update_tarea(id_tarea, nueva_titulo, nueva_descripcion, nuevo_estatus):
    conn = conexion()
    try:
        with conn.cursor() as cur:
            cur.execute(
                'UPDATE  tareas  SET titulo=%s, descripcion=%s, estado=%s WHERE id_tarea=%s',
                [nueva_titulo, nueva_descripcion, nuevo_estatus, id_tarea]
            )
            conn.commit()
            return True
    except Exception as e:
        print(f"Error al actualizar: {e}")
        return False
    finally:
        conn.close()


# Eliminar tarea
def Delete_tareas(id_tarea):
    conn = conexion()
    try:
        with conn.cursor() as cur:
            cur.execute(
                'DELETE FROM tareas WHERE id_tarea=%s',
                [id_tarea]
            )
            conn.commit()
            return True
    except Exception as e:
        print(f"Error al eliminar: {e}")
        return False
    finally:
        conn.close()