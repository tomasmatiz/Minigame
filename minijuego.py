# ===========================
# Ciudad Infestada
# ===========================

def mostrar_menu():
    print("\n---------------------------------------------")
    print("---------------------------------------------")
    print("Ciudad Infestada")
    print("---------------------------------------------")
    print("---------------------------------------------")

    print("\n1) Comenzar el Juego")
    print("2) Mostrar el historial")
    print("3) Salir")


# Se valida las opciónes tanto para el menú como para las opciones del juego    
def elegir_opcion():
    opcion = input("Ingrese el valor númerico: ")
    # Si se ingresa una opción distinto a 1, 2 o 3, se pide hasta que ingrese un valor correcto
    while opcion != "1" and opcion != "2" and opcion != "3":
        print("Opcion invalida, intente de nuevo.")
        opcion = input("Ingrese el valor númerico: ")
    return opcion

# Se solicita el nombre del jugador
def ingresar_nombre():
    nombre = input("\nIngresá tu nombre: ")
    return nombre

# Se define el nombre del personaje, siempre comienza con 100 de vida
# Cada opción ingresada es validada con elegir_opcion()
# Cada opción elegida influye en la salud del personaje 
# Una vez terminada la función retorna el nombre del personaje, la salud y el estado
def juego():
    nombre = ingresar_nombre()
    salud = 100

    print("\nTe despertás en una casa abandonada en medio del apocalipsis zombie.")
    print("Escuchás golpes en la puerta.")
    print("1) Mirar por la cerradura")
    print("2) Esconderse debajo de la mesa")
    print("3) Salir por la ventana")

    opcion1 = elegir_opcion()

    if opcion1 == "1":
        print("Un zombie rompe la puerta y te araña (-40 salud)")
        salud -= 40
    elif opcion1 == "2":
        print("Te ocultás a tiempo. El zombie entra y se va. (Sin daño)")
    else:
        print("Te tirás por la ventana y te raspás con los vidrios (-20 salud)")
        salud -= 20

    print("\nCaminás por la calle y encontrás una tienda saqueada.")
    print("1) Buscar comida")
    print("2) Correr sin detenerte")
    print("3) Gritar para ver si hay alguien")

    opcion2 = elegir_opcion()

    if opcion2 == "1":
        print("Encontrás una lata y recuperás energía (+20 salud)")
        # Si el personaje tiene la salud menor o igual a 80 se suma la salud, si la salud esta intacta no incrementa la salud
        if salud <= 80:
            salud += 20
        else:
            salud += 0
    elif opcion2 == "2":
        print("Corriendo te caés y te golpeás (-30 salud)")
        salud -= 30
    else:
        print("Gritás… y atraés una horda (-70 salud)")
        salud -= 70

    if salud > 0:
        print(f"\n¡Sobreviviste, felicitaciones {nombre}! Salud restante: {salud}")
        estado = "VIVO"
    else:
        print(f"\nLos zombies te alcanzaron… {nombre} ha muerto.")
        estado = "MUERTO"

    return nombre, salud, estado

# Muestra el historial de cada personaje 
def mostrar_historial(historial):
    if len(historial) == 0:
        print("\nTodavía no hay partidas registradas.")
        return
    
    print("\n----HISTORIAL----")

    print("\nGanadores: ")
    # Recorre la tupla, si el estado del personaje es VIVO se muestra en Ganadores
    for partida in historial:
        if partida[2] == "VIVO":
            print(f"Jugador: {partida[0]} - Salud: {partida[1]} - {partida[2]}")

    # Recorre la tupla, si el estado del personaje es MUERTO se muestra en Perdedores
    print("\nPerdedores: ")
    for partida in historial:
        if partida[2] == "MUERTO":
            print(f"Jugador: {partida[0]} - Salud: {partida[1]} - {partida[2]}")


# Programa Principal

historial = []

infinito = "1"
# Ejecutamos el menu mientras que el valor de la opción sea igual a 1
# Si seleccionamos la tercera opción, a la variable infinito se le asigna el valor de 2 y termina el programa
while infinito == "1":
    mostrar_menu()
    opcion = elegir_opcion()
    if opcion == "1":
        # Desempaquetamos los valores retornados del juego
        nombre, salud, estado = juego()
        # Terminado el juego almacenamos los valores del jugador en una tupla y lo agregamos a la lista de historial
        historial.append((nombre, salud, estado))
    elif opcion == "2":
        mostrar_historial(historial)
    else:
        infinito = "0"

print("\nEl juego a Terminado!")