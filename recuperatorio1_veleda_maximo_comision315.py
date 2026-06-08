codigos = []
nombres = []
precios = []
stocks = []

def cargar_producto():
    continuar = "s"
    while continuar == "s":
            
        codigo = int(input("Ingrese código: "))
        repetido = False
        i = 0
        while i < len(codigos):
            if codigos[i] == codigo:
                repetido = True
            i += 1

        if repetido == True:
            print("Código repetido")

        else:
            nombre = input("Ingrese nombre: ")

            precio = float(input("Ingrese precio: "))
            while precio <= 0:
                print("El precio debe ser mayor a 0")
                precio = float(input("Ingrese precio: "))

            stock = int(input("Ingrese stock: "))
            while stock < 0:
                print("El stock no puede ser negativo")
                stock = int(input("Ingrese stock: "))

            codigos.append(codigo)
            nombres.append(nombre)
            precios.append(precio)
            stocks.append(stock)

            continuar = input("Si desea continuar pulse s, de lo contrario pulse n: ")

def mostrar_productos():
    if len(codigos) == 0:
        print("No hay productos cargados")

    else:
        i = 0

        while i < len(codigos):
            print("\nProducto", i + 1)
            print("Código:", codigos[i])
            print("Nombre:", nombres[i])
            print("Precio:", precios[i])
            print("Stock:", stocks[i])

            i = i + 1

def buscar_producto():
    buscar = int(input("Ingrese código a buscar: "))
    encontrado = False
    i = 0

    while i < len(codigos):

        if codigos[i] == buscar:
            print("\nProducto encontrado")
            print("Código:", codigos[i])
            print("Nombre:", nombres[i])
            print("Precio:", precios[i])
            print("Stock:", stocks[i])

            encontrado = True
        i = i + 1

    if encontrado == False:

        print("Producto no encontrado")

def ordenar_productos():
    i = 0
    while i < len(precios) - 1:

        j = 0
        while j < len(precios) - 1 - i:

            if precios[j] > precios[j + 1]:

                aux = precios[j]
                precios[j] = precios[j + 1]
                precios[j + 1] = aux

                aux = nombres[j]
                nombres[j] = nombres[j + 1]
                nombres[j + 1] = aux

                aux = codigos[j]
                codigos[j] = codigos[j + 1]
                codigos[j + 1] = aux

                aux = stocks[j]
                stocks[j] = stocks[j + 1]
                stocks[j + 1] = aux
            j = j + 1
        i = i + 1
    print("Productos ordenados correctamente")
    print(precios)


def menor_stock ():
    if len(stocks) == 0:
        print("No hay productos cargados")

    else:
        menor = stocks[0]
        posicion = 0
        i = 1

        while i < len(stocks):
            if stocks[i] < menor:
                menor = stocks[i]
                posicion = i
            i = i + 1

        print("\nProducto con menor stock")
        print("Código:", codigos[posicion])
        print("Nombre:", nombres[posicion])
        print("Precio:", precios[posicion])
        print("Stock:", stocks[posicion])




def valor_inventario():
    total = 0
    i = 0

    while i < len(precios):
        total = total + (precios[i] * stocks[i])
        i = i + 1

    print("Valor total del inventario:", total)


def menu():
    print("\n==============================")
    print(" SUPERMERCADO PYTHON MARKET")
    print("==============================")
    print("1. Cargar producto")
    print("2. Mostrar productos")
    print("3. Buscar producto por código")
    print("4. Ordenar productos por precio")
    print("5. Mostrar producto con menor stock")
    print("6. Calcular valor total del inventario")
    print("7. Salir")

    opcion = int(input("Ingrese una opción: "))

    return opcion



opcion = 0

while opcion != 7:

    opcion = menu()

    if opcion == 1:
        cargar_producto()

    elif opcion == 2:
        cargar_producto()
        mostrar_productos()

    elif opcion == 3:
        cargar_producto()
        buscar_producto()

    elif opcion == 4:
        cargar_producto()
        ordenar_productos()

    elif opcion == 5:
        cargar_producto()
        menor_stock()

    elif opcion == 6:
        cargar_producto()
        valor_inventario()

    elif opcion == 7:
        print("Programa finalizado")

    else:
        print("Opción inválida")