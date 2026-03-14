import psycopg2

def conexion():
    return psycopg2.connect(
        host='localhost',
        user='postgres',
        password='linux123',
        database='trabajo_db',
        port = 5432
    )

















'''
try:
    conexion=psycopg2.connect(
        host='localhost',
        user='postgres',
        password='linux123',
        database='trabajo_db'    
    )
    print('Conexion Exitosa')
    cursor=conexion.cursor ##intermediario entre python y la base de datos 
    cursor.execute('SELECT version()')##Esto envía una consulta SQL al servidor
    row=cursor.fetchone()##devuelve fila por fila la tabla de mi base de datos 
    print(row)
    
except Exception as ex:
    print(ex)

'''    