from funcionesportafolio import menu,insertar,listar,actualizar,eliminar,salir

print ("Bienvenido al gestor de piezas del Portafolio")
while True:
    menu()
    opcion = int(input("Escoge una opcion: "))
    print("La opción que has escogido es: ",opcion)
    if opcion == 1:
        insertar()
    elif opcion == 2:
        listar()
    elif opcion == 3:
        actualizar()
    elif opcion == 4:
        eliminar()
    elif opcion == 5:
        salir()