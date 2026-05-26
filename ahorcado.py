# IMPORTACIÓN DE LIBRERÍAS
# Se importa la librería random para escoger palabras aleatorias
import random

# VARIABLES DE CATEGORÍAS
# variables que almacena categorías y palabras tipo diccionario
categorias = {
 # Categoría de programación
 "Programación": [ "python","variable", "condicional","funcion","algoritmo" ],

 # Categoría de animales
 "Animales": ["elefante", "jirafa","murcielago","cocodrilo","tigre"],

 # Categoría de países
 "Paises": ["colombia","argentina","canada","mexico","australia"] }

# VARIABLES GLOBALES
# Se inportan las variables globales para almacenar puntaje, victorias y derrotas

# Variable que guarda el puntaje total
puntaje = 0

# Variable que almacena las victorias
partidas_ganadas = 0

# Variable que almacena las derrotas
partidas_perdidas = 0

# FUNCIÓN DE MENÚ

def mostrar_menu():
 #Esta función muestra el menú principal del programa.
 print("\nMENÚ ")

 # Opción para iniciar el juego
 print("1. Jugar")

 # Opción para ver estadísticas
 print("2. Ver estadísticas")

 # Opción para salir del programa
 print("3. Salir")

# FUNCIÓN DE LAS CATEGORÍAS

def seleccionar_categoria():

#Esta función permite al usuario seleccionar una categoría.
 print("\nCategorías disponibles:")

 # Convierte las claves del diccionario en lista
 lista_categorias = list(categorias.keys())

 # Ciclo for para mostrar las categorías
 for i in range(len(lista_categorias)):

 print(f"{i + 1}. {lista_categorias[i]}")

 # Ciclo infinito hasta que el usuario ingrese una opción válida
 while True:

 try:

 # Solicita la categoría
 opcion = int(input("Seleccione una categoría: "))

 # Verifica si la opción existe
 if opcion >= 1 and opcion <= len(lista_categorias):

 # Retorna la categoría elegida
 return lista_categorias[opcion - 1]

 else:

 # Mensaje de error
 print("Opción inválida.")

 except:

 # Error si no escribe un número
 print("Debe ingresar un número.")

# FUNCIÓN DE NIVEL DE DIFICULTAD
def seleccionar_dificultad():

 #Esta función permite que el usuario escoga el nivel de dificultad.
 print("\nDificultades:")
 print("1. Fácil (8 intentos)")
 print("2. Media (6 intentos)")
 print("3. Difícil (4 intentos)")

 while True:

 try:

 # Solicita la dificultad
 opcion = int(input("Seleccione dificultad: "))

 # Retorna la cantidad de intentos
 if opcion == 1:
 return 8

 elif opcion == 2:
 return 6

 elif opcion == 3:
 return 4

 else:

 print("Opción incorrecta.") # Error si el usuario no escoge una opción válida

 except:

 print("Ingrese un número válido.") # Error si el ususuario no escribe un número

# FUNCIÓN MOSTRAR PALABRA

def mostrar_palabra(palabra, letras_adivinadas):
 # Esta función muestra la palabra oculta usando guiones bajos

 # Variable donde se almacena el estado
 estado = ""

 # Recorre cada letra de la palabra
 for letra in palabra:

 # Verifica si la letra ya fue adivinada
 if letra in letras_adivinadas:
 # Muestra la letra
 estado += letra + " "

 else:
 # Muestra guion bajo
 estado += "_ "

 # Retorna el estado actual
 return estado

# FUNCIÓN PRINCIPAL DEL JUEGO

def jugar():

#Función principal donde se ejecuta todo el juego.

 # Se usan variables globales
 global puntaje
 global partidas_ganadas
 global partidas_perdidas

 # Guarda la categoría elegida
 categoria = seleccionar_categoria()

 # Escoge una palabra aleatoria
 palabra = random.choice(categorias[categoria])

 # Guarda los intentos según dificultad
 intentos = seleccionar_dificultad()

 # Lista para almacenar letras usadas
 letras_adivinadas = []

 # Variable para verificar victoria
 ganador = False

 print("\n========== INICIO DEL JUEGO ==========")

 # Muestra la categoría seleccionada
 print("Categoría:", categoria)

 # Ciclo principal del juego
 while intentos > 0:

 # Obtiene el estado de la palabra
 estado = mostrar_palabra(palabra,letras_adivinadas)

 # Muestra la palabra
 print("\nPalabra:", estado)

 # Muestra intentos restantes
 print("Intentos restantes:", intentos)

 # Verifica si el jugador ganó
 if "_" not in estado:

 ganador = True
 break

 # Solicita una letra
 letra = input(
 "Ingrese una letra: "
 ).lower()

 # Verifica que solo sea una letra
 if len(letra) != 1:

 print("Debe ingresar SOLO una letra.")
 continue

 # Verifica letras repetidas
 if letra in letras_adivinadas:

 print("Ya ingresaste esa letra.")
 continue

 # Guarda la letra
 letras_adivinadas.append(letra)

 # Verifica si la letra existe
 if letra in palabra:

 print("¡Correcto!")

 else:

 print("Incorrecto.")

 # Resta un intento
 intentos -= 1

 # RESULTADO FINAL

 # Verifica si ganó
 if ganador:

 print("\n¡GANASTE!") # Felicita al jugador por ganar

 print("La palabra era:", palabra) # Muestra la palabra correcta

 # Suma puntos
 puntaje += 10

 # Suma victoria
 partidas_ganadas += 1

 else:

 print("\nPERDISTE") # Indica que el jugador perdió

 print("La palabra era:", palabra) # Muestra la palabra correcta

 # Suma derrota
 partidas_perdidas += 1

# FUNCIÓN ESTADÍSTICAS
def ver_estadisticas():
 # Esta función muestra las estadísticas del jugador

 print("\n ESTADÍSTICAS ")

 # Muestra el puntaje
 print("Puntaje total:", puntaje)

 # Muestra partidas ganadas
 print("Partidas ganadas:", partidas_ganadas)

 # Muestra partidas perdidas
 print("Partidas perdidas:", partidas_perdidas)

# PROGRAMA PRINCIPAL
# Ciclo infinito del menú
while True:

 # Llama la función menú
 mostrar_menu()

 try:

 # Solicita opción
 opcion = int(
 input("Seleccione una opción: ")
 )

 # Opción jugar
 if opcion == 1:

 jugar()

 # Opción estadísticas
 elif opcion == 2:

 ver_estadisticas()

 # Opción salir
 elif opcion == 3:

 print("\nGracias por jugar.")

 # Finaliza el ciclo
 break

 else:

 print("Opción inválida.")

 except:

 # Error si escribe texto
 print("Debe ingresar un número.")
