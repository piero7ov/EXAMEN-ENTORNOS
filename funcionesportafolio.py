import mysql.connector

conexion = mysql.connector.connect(
  host="localhost",
  port=3307, 
  user="usuarioportafolio",
  password="usuarioportafolio",
  database="portafolioexamen1"
)

cursor = conexion.cursor() 

def menu():
    print("Escoge una opcion:")
    print("1. Insertar una pieza")
    print("2. Listar las piezas")
    print("3. Actualizar la piezas")
    print("4. Eliminar una pieza")
    print("5. Cerrar programa")

def insertar():
    titulo = input("Ingresa el titulo a ingresar: ")
    descripcion = input("Ingresa la descripcion a ingresar: ")
    fecha = input("Ingresa la fecha a ingresar: ")
    id_categoria =input("ID de la categoria a ingresar:")
    cursor.execute("INSERT INTO piezasportafolio VALUES (NULL,'"+titulo+"','"+descripcion+"','"+fecha+"',"+id_categoria+");")
    conexion.commit()
    
    
def listar():
    cursor.execute("SELECT * FROM piezasportafolio;")
    lineas = cursor.fetchall()
    for linea in lineas:
        print(linea)
        
def actualizar():
    Identificador = input("Introduce el Identificador a actualizar: ")
    titulo = input("Ingresa el nuevo titulo a ingresar: ")
    descripcion = input("Ingresa la nueva descripcion a ingresar: ")
    fecha = input("Ingresa la nueva fecha a ingresar: ")
    id_categoria =input("ID de la categoria nueva a ingresar:")
    cursor.execute('''
    UPDATE piezasportafolio
    SET
    titulo = "'''+titulo+'''",
    descripcion = "'''+descripcion+'''",
    fecha = "'''+fecha+'''",
    id_categoria = '''+id_categoria+'''
    WHERE Identificador = '''+Identificador+'''
    ''')
    conexion.commit()
    
def eliminar():
    Identificador = input("Introduce el Identificador a eliminar: ")
    cursor.execute("DELETE FROM piezasportafolio WHERE Identificador = "+Identificador+";")
    conexion.commit()
    
def salir():
    print("Saliendo del programa...")
    exit()