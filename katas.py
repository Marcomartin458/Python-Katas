from functools import reduce


# 1. ENUNCIADO:
# Escribe una función que reciba una cadena de texto como parámetro y
# devuelva un diccionario con las frecuencias de cada letra en la
# cadena. Los espacios no deben ser considerados.
# ---------------------------------------------------------------------
# Resolución: recorremos cada carácter, si no es un espacio, lo usamos como
# clave de un diccionario y vamos sumando 1 cada vez que aparece.
# Truco: dic.get(letra, 0) devuelve 0 si la letra no existe todavía.
# =====================================================================

def frecuencia_letras(texto):
    frecuencias = {}
    for letra in texto:
        if letra != " ":
            frecuencias[letra] = frecuencias.get(letra, 0) + 1
    return frecuencias


# Caso de uso:
print("1. Frecuencia de letras:", frecuencia_letras("hola mundo"))


# ---------------------------------------------------------------------
# 2. ENUNCIADO:
# Dada una lista de números, obtén una nueva lista con el doble de
# cada valor. Usa la función map().
# ---------------------------------------------------------------------
# Resolución: map aplica una función a cada elemento. Usamos una lambda que
# multiplica por 2. map devuelve un "iterador", por eso lo envolvemos
# en list() para verlo como lista normal.
# =====================================================================

def duplicar_valores(numeros):
    return list(map(lambda x: x * 2, numeros))


# Caso de uso:
print("2. Duplicar valores:", duplicar_valores([1, 2, 3]))


# ---------------------------------------------------------------------
# 3. ENUNCIADO:
# Escribe una función que tome una lista de palabras y una palabra
# objetivo como parámetros. La función debe devolver una lista con
# todas las palabras de la lista original que contengan la palabra
# objetivo.
# ---------------------------------------------------------------------
# Resolución: recorremos la lista y comprobamos si "objetivo in palabra".
# El operador "in" en strings comprueba si una subcadena está contenida.
# =====================================================================

def palabras_que_contienen(lista_palabras, objetivo):
    resultado = []
    for palabra in lista_palabras:
        if objetivo in palabra:
            resultado.append(palabra)
    return resultado


# Caso de uso:
print("3. Palabras que contienen 'at':", palabras_que_contienen(["gato", "perro", "pato"], "at"))


# ---------------------------------------------------------------------
# 4. ENUNCIADO:
# Genera una función que calcule la diferencia entre los valores de
# dos listas. Usa la función map().
# ---------------------------------------------------------------------
# Resolución: map puede recibir MÁS de una lista si la función tiene 2
# parámetros: map(funcion, lista1, lista2) va emparejando elemento a
# elemento (lista1[0] con lista2[0], lista1[1] con lista2[1], etc.)
# =====================================================================

def diferencia_listas(lista1, lista2):
    return list(map(lambda a, b: a - b, lista1, lista2))


# Caso de uso:
print("4. Diferencia de listas:", diferencia_listas([10, 20, 30], [1, 2, 3]))


# ---------------------------------------------------------------------
# 5. ENUNCIADO:
# Escribe una función que tome una lista de números como parámetro y
# un valor opcional nota_aprobado (por defecto 5). La función debe
# calcular la media de los números en la lista y determinar si la
# media es mayor o igual que nota_aprobado. Si es así, el estado será
# "aprobado"; de lo contrario, "suspenso". La función debe devolver
# una tupla que contenga la media y el estado.
# ---------------------------------------------------------------------
# Resolución: un parámetro con valor por defecto se define como
# "def funcion(param=valor)". La media se calcula con sum(lista)/len(lista).
# Devolvemos una tupla con "return valor1, valor2" (Python la empaqueta solo).
# =====================================================================

def media_y_estado(numeros, nota_aprobado=5):
    media = sum(numeros) / len(numeros)
    estado = "aprobado" if media >= nota_aprobado else "suspenso"
    return media, estado


# Caso de uso:
print("5. Media y estado:", media_y_estado([4, 6, 8]))


# ---------------------------------------------------------------------
# 6. ENUNCIADO:
# Escribe una función que calcule el factorial de un número de manera
# recursiva.
# ---------------------------------------------------------------------
# Resolución: una función recursiva se llama a sí misma. Necesita:
#   - un CASO BASE que detiene la recursión (factorial de 0 o 1 es 1)
#   - una llamada recursiva que se acerque al caso base (n * factorial(n-1))
# =====================================================================

def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)


# Caso de uso:
print("6. Factorial de 5:", factorial(5))


# ---------------------------------------------------------------------
# 7. ENUNCIADO:
# Genera una función que convierta una lista de tuplas a una lista de
# strings. Usa la función map().
# ---------------------------------------------------------------------
# Resolución: convertimos cada tupla a texto con str(tupla).
# =====================================================================

def tuplas_a_strings(lista_tuplas):
    return list(map(lambda t: str(t), lista_tuplas))


# Caso de uso:
print("7. Tuplas a strings:", tuplas_a_strings([(1, 2), (3, 4)]))


# ---------------------------------------------------------------------
# 8. ENUNCIADO:
# Escribe un programa que pida al usuario dos números e intente
# dividirlos. Si el usuario ingresa un valor no numérico o intenta
# dividir por cero, maneja esas excepciones de manera adecuada y
# muestra un mensaje indicando si la división fue exitosa o no.
# ---------------------------------------------------------------------
# Resolución: dentro de try metemos el código que puede fallar:
#   - convertir texto a número (float()) puede lanzar ValueError
#   - dividir entre 0 lanza ZeroDivisionError
# Capturamos cada tipo de error por separado con "except TipoError:".
# =====================================================================

def dividir_con_input():
    try:
        a = float(input("Introduce el primer número: "))
        b = float(input("Introduce el segundo número: "))
        resultado = a / b
        print(f"División exitosa. Resultado: {resultado}")
    except ValueError:
        print("Error: debes introducir valores numéricos.")
    except ZeroDivisionError:
        print("Error: no se puede dividir entre cero.")


# Caso de uso (pide datos por teclado, descomenta para probarlo):
# dividir_con_input()


# ---------------------------------------------------------------------
# 9. ENUNCIADO:
# Escribe una función que tome una lista de nombres de mascotas como
# parámetro y devuelva una nueva lista excluyendo ciertas mascotas
# prohibidas en España. La lista de mascotas a excluir es ["Mapache",
# "Tigre", "Serpiente Pitón", "Cocodrilo", "Oso"]. Usa la función
# filter().
# ---------------------------------------------------------------------
# Resolución: filter se queda con los elementos donde la condición es True.
# Aquí la condición es "la mascota NO está en la lista de prohibidas".
# =====================================================================

def mascotas_permitidas(lista_mascotas):
    prohibidas = ["Mapache", "Tigre", "Serpiente Pitón", "Cocodrilo", "Oso"]
    return list(filter(lambda mascota: mascota not in prohibidas, lista_mascotas))


# Caso de uso:
print("9. Mascotas permitidas:", mascotas_permitidas(["Perro", "Tigre", "Gato", "Oso"]))


# ---------------------------------------------------------------------
# 10. ENUNCIADO:
# Escribe una función que reciba una lista de números y calcule su
# promedio. Si la lista está vacía, lanza una excepción personalizada
# y maneja el error adecuadamente.
# ---------------------------------------------------------------------
# Resolución: para crear tu propia excepción, defines una clase que hereda
# de Exception. Luego la lanzas con "raise MiExcepcion('mensaje')".
# =====================================================================

class ListaVaciaError(Exception):
    pass


def promedio_lista(numeros):
    try:
        if len(numeros) == 0:
            raise ListaVaciaError("La lista está vacía, no se puede calcular el promedio.")
        return sum(numeros) / len(numeros)
    except ListaVaciaError as error:
        print(f"Error: {error}")
        return None


# Caso de uso:
print("10. Promedio lista vacía:", promedio_lista([]))
print("10. Promedio lista normal:", promedio_lista([1, 2, 3]))


# ---------------------------------------------------------------------
# 11. ENUNCIADO:
# Escribe un programa que pida al usuario que introduzca su edad. Si
# el usuario ingresa un valor no numérico o un valor fuera del rango
# esperado (por ejemplo, menor que 0 o mayor que 120), maneja las
# excepciones adecuadamente.
# ---------------------------------------------------------------------
# Resolución: igual que el ejercicio 8, combinamos try/except para el tipo
# de dato (ValueError) con un if normal para comprobar el rango (0-120).
# =====================================================================

def pedir_edad():
    try:
        edad = int(input("Introduce tu edad: "))
        if edad < 0 or edad > 120:
            print("Error: la edad debe estar entre 0 y 120.")
        else:
            print(f"Tu edad es {edad}.")
    except ValueError:
        print("Error: debes introducir un número entero.")


# Caso de uso:
pedir_edad()


# ---------------------------------------------------------------------
# 12. ENUNCIADO:
# Genera una función que, al recibir una frase, devuelva una lista con
# la longitud de cada palabra. Usa la función map().
# ---------------------------------------------------------------------
# Resolución: frase.split() separa el texto en una lista de palabras por
# los espacios. Luego map(len, lista_palabras) da la longitud de cada una.
# =====================================================================

def longitudes_palabras(frase):
    palabras = frase.split()
    return list(map(len, palabras))


# Caso de uso:
print("12. Longitudes de palabras:", longitudes_palabras("hola que tal estas"))


# ---------------------------------------------------------------------
# 13. ENUNCIADO:
# Genera una función que, para un conjunto de caracteres, devuelva una
# lista de tuplas con cada letra en mayúsculas y minúsculas. Las
# letras no pueden estar repetidas. Usa la función map().
# ---------------------------------------------------------------------
# Resolución: usamos un set() para que no haya letras repetidas de entrada,
# y map aplica una función que devuelve una tupla (mayus, minus) por letra.
# =====================================================================

def mayus_minus(caracteres):
    letras_unicas = set(caracteres)
    return list(map(lambda c: (c.upper(), c.lower()), letras_unicas))


# Caso de uso:
print("13. Mayúsculas y minúsculas:", mayus_minus("abcabc"))


# ---------------------------------------------------------------------
# 14. ENUNCIADO:
# Crea una función que retorne las palabras de una lista que comiencen
# con una letra en específico. Usa la función filter().
# ---------------------------------------------------------------------
# Resolución: startswith() comprueba si un string empieza con cierto texto.
# =====================================================================

def palabras_que_empiezan_por(lista_palabras, letra):
    return list(filter(lambda p: p.startswith(letra), lista_palabras))


# Caso de uso:
print("14. Palabras que empiezan por 'p':", palabras_que_empiezan_por(["perro", "gato", "pato"], "p"))


# ---------------------------------------------------------------------
# 15. ENUNCIADO:
# Crea una función lambda que sume 3 a cada número de una lista dada.
# ---------------------------------------------------------------------
# Resolución: usamos lambda como protagonista para sumar 3.
# =====================================================================

sumar_3 = lambda numeros: list(map(lambda x: x + 3, numeros))


# Caso de uso:
print("15. Sumar 3:", sumar_3([1, 2, 3]))


# ---------------------------------------------------------------------
# 16. ENUNCIADO:
# Escribe una función que tome una cadena de texto y un número entero
# como parámetros y devuelva una lista de todas las palabras que
# sean más largas que n. Usa la función filter().
# ---------------------------------------------------------------------
# Resolución: texto.split() separa en palabras, y filter comprueba la longitud.
# =====================================================================

def palabras_mas_largas_que(texto, n):
    palabras = texto.split()
    return list(filter(lambda p: len(p) > n, palabras))


# Caso de uso:
print("16. Palabras más largas que 4:", palabras_mas_largas_que("el perro corre rapido", 4))


# ---------------------------------------------------------------------
# 17. ENUNCIADO:
# Crea una función que tome una lista de dígitos y devuelva el número
# correspondiente. Por ejemplo, [5,7,2] corresponde al número 572. Usa
# la función reduce().
# ---------------------------------------------------------------------
# Resolución: reduce va acumulando: empieza con acumulador=0, y por cada
# dígito hace acumulador = acumulador*10 + digito.
# [5,7,2] -> (0*10+5)=5 -> (5*10+7)=57 -> (57*10+2)=572
# =====================================================================

def digitos_a_numero(digitos):
    return reduce(lambda acumulador, digito: acumulador * 10 + digito, digitos, 0)


# Caso de uso:
print("17. Dígitos a número:", digitos_a_numero([5, 7, 2]))


# ---------------------------------------------------------------------
# 18. ENUNCIADO:
# Escribe un programa en Python que cree una lista de diccionarios con
# información de estudiantes (nombre, edad, calificación) y use filter
# para extraer a los estudiantes con una calificación mayor o igual a
# 90.
# ---------------------------------------------------------------------
# Resolución: cada estudiante es un diccionario; accedemos con estudiante["calificacion"].
# =====================================================================

def estudiantes_destacados(estudiantes):
    return list(filter(lambda est: est["calificacion"] >= 90, estudiantes))


# Caso de uso:
estudiantes_ejemplo = [
    {"nombre": "Ana", "edad": 20, "calificacion": 95},
    {"nombre": "Luis", "edad": 22, "calificacion": 80},
]
print("18. Estudiantes destacados:", estudiantes_destacados(estudiantes_ejemplo))


# ---------------------------------------------------------------------
# 19. ENUNCIADO:
# Crea una función lambda que filtre los números impares de una lista
# dada.
# ---------------------------------------------------------------------
# Resolución: filter con una lambda que comprueba si el número es impar (x % 2 != 0).
# =====================================================================

filtrar_impares = lambda numeros: list(filter(lambda x: x % 2 != 0, numeros))


# Caso de uso:
print("19. Filtrar impares:", filtrar_impares([1, 2, 3, 4, 5]))


# ---------------------------------------------------------------------
# 20. ENUNCIADO:
# Para una lista con elementos de tipo integer y string, obtén una
# nueva lista solo con los valores int. Usa la función filter().
# ---------------------------------------------------------------------
# Resolución: isinstance(valor, int) comprueba el tipo del dato.
# OJO: en Python, True/False también son "int" técnicamente, pero para
# este ejercicio no hace falta preocuparse de ese caso.
# =====================================================================

def solo_enteros(lista_mixta):
    return list(filter(lambda x: isinstance(x, int), lista_mixta))


# Caso de uso:
print("20. Solo enteros:", solo_enteros([1, "a", 2, "b", 3]))


# ---------------------------------------------------------------------
# 21. ENUNCIADO:
# Crea una función que calcule el cubo de un número dado mediante una
# función lambda.
# ---------------------------------------------------------------------
# Resolución: lambda x: x ** 3 calcula el cubo de un número.
# =====================================================================

cubo = lambda x: x ** 3


# Caso de uso:
print("21. Cubo de 3:", cubo(3))


# ---------------------------------------------------------------------
# 22. ENUNCIADO:
# Dada una lista numérica, obtén el producto total de los valores. Usa
# la función reduce().
# ---------------------------------------------------------------------
# Resolución: reduce con una lambda que multiplica dos valores.
# =====================================================================

def producto_total(numeros):
    return reduce(lambda a, b: a * b, numeros)


# Caso de uso:
print("22. Producto total:", producto_total([1, 2, 3, 4]))


# ---------------------------------------------------------------------
# 23. ENUNCIADO:
# Concatena una lista de palabras. Usa la función reduce().
# ---------------------------------------------------------------------
# Resolución: reduce con una lambda que concatena dos cadenas.
# =====================================================================

def concatenar_palabras(palabras):
    return reduce(lambda a, b: a + " " + b, palabras)


# Caso de uso:
print("23. Concatenar palabras:", concatenar_palabras(["hola", "que", "tal"]))


# ---------------------------------------------------------------------
# 24. ENUNCIADO:
# Calcula la diferencia total en los valores de una lista. Usa la
# función reduce().
# ---------------------------------------------------------------------
# Resolución: reduce con una lambda que resta dos valores.
# =====================================================================

def diferencia_total(numeros):
    return reduce(lambda a, b: a - b, numeros)


# Caso de uso:
print("24. Diferencia total:", diferencia_total([10, 3, 2]))


# ---------------------------------------------------------------------
# 25. ENUNCIADO:
# Crea una función que cuente el número de caracteres en una cadena de
# texto dada.
# ---------------------------------------------------------------------
# Resolución: la función len() ya cuenta caracteres directamente.
# =====================================================================

def contar_caracteres(texto):
    return len(texto)


# Caso de uso:
print("25. Contar caracteres:", contar_caracteres("hola mundo"))


# ---------------------------------------------------------------------
# 26. ENUNCIADO:
# Crea una función lambda que calcule el resto de la división entre
# dos números dados.
# ---------------------------------------------------------------------
# Resolución: el operador % (módulo) da el resto de una división.
# =====================================================================

resto_division = lambda a, b: a % b


# Caso de uso:
print("26. Resto de división:", resto_division(10, 3))


# ---------------------------------------------------------------------
# 27. ENUNCIADO:
# Crea una función que calcule el promedio de una lista de números.
# ---------------------------------------------------------------------
# Resolución: sum(lista) da la suma de todos los elementos, len(lista) da la cantidad de elementos.
# =====================================================================

def promedio(numeros):
    return sum(numeros) / len(numeros)


# Caso de uso:
print("27. Promedio:", promedio([1, 2, 3, 4]))


# ---------------------------------------------------------------------
# 28. ENUNCIADO:
# Crea una función que busque y devuelva el primer elemento duplicado
# en una lista dada.
# ---------------------------------------------------------------------
# Resolución: recorremos la lista guardando lo que ya hemos visto en un set(). En cuanto un elemento
# ya está en el set, es el primer duplicado.
# =====================================================================

def primer_duplicado(lista):
    vistos = set()
    for elemento in lista:
        if elemento in vistos:
            return elemento
        vistos.add(elemento)
    return None  


# Caso de uso:
print("28. Primer duplicado:", primer_duplicado([1, 2, 3, 2, 4]))


# ---------------------------------------------------------------------
# 29. ENUNCIADO:
# Crea una función que convierta una variable en una cadena de texto y
# enmascare todos los caracteres con el carácter '#' excepto los
# últimos cuatro.
# ---------------------------------------------------------------------
# Resolución: convertimos a string con str(), calculamos cuántos caracteres
# hay que enmascarar (todos menos los 4 últimos) y usamos slicing:
# texto[-4:] son los últimos 4 caracteres.
# =====================================================================

def enmascarar(valor):
    texto = str(valor)
    if len(texto) <= 4:
        return texto
    parte_oculta = "#" * (len(texto) - 4)
    parte_visible = texto[-4:]
    return parte_oculta + parte_visible


# Caso de uso:
print("29. Enmascarar:", enmascarar("123456789"))


# ---------------------------------------------------------------------
# 30. ENUNCIADO:
# Crea una función que determine si dos palabras son anagramas, es
# decir, si están formadas por las mismas letras pero en diferente
# orden.
# ---------------------------------------------------------------------
# Resolución: dos palabras son anagramas si, ordenando sus letras, quedan
# igual. sorted("aeb") -> ['a','b','e']. Ignoramos mayúsculas con lower().
# =====================================================================

def son_anagramas(palabra1, palabra2):
    return sorted(palabra1.lower()) == sorted(palabra2.lower())


# Caso de uso:
print("30. Son anagramas:", son_anagramas("amor", "roma"))


# ---------------------------------------------------------------------
# 31. ENUNCIADO:
# Crea una función que solicite al usuario ingresar una lista de
# nombres y luego un nombre para buscar en esa lista. Si el nombre
# está en la lista, imprime un mensaje indicando que fue encontrado;
# de lo contrario, lanza una excepción.
# ---------------------------------------------------------------------
# Resolución: usamos input() para pedir datos al usuario, y split(",") para separar los nombres. Luego comprobamos si el nombre buscado está en la lista.
# =====================================================================

def buscar_nombre_input():
    entrada = input("Introduce nombres separados por comas: ")
    nombres = [n.strip() for n in entrada.split(",")]
    buscado = input("¿Qué nombre quieres buscar? ")
    try:
        if buscado not in nombres:
            raise ValueError(f"'{buscado}' no se encuentra en la lista.")
        print(f"'{buscado}' fue encontrado en la lista.")
    except ValueError as error:
        print(f"Error: {error}")


# Caso de uso:
buscar_nombre_input()


# ---------------------------------------------------------------------
# 32. ENUNCIADO:
# Crea una función que tome un nombre completo y una lista de
# empleados, busque el nombre en la lista y devuelva el puesto del
# empleado si se encuentra; de lo contrario, devuelve un mensaje
# indicando que la persona no trabaja aquí.
# ---------------------------------------------------------------------
# Resolución: empleados es una lista de diccionarios, ej:
# [{"nombre": "Ana Pérez", "puesto": "Backend"}]
# Recorremos hasta encontrar el que coincide.
# =====================================================================

def buscar_puesto(nombre_completo, empleados):
    for empleado in empleados:
        if empleado["nombre"] == nombre_completo:
            return empleado["puesto"]
    return f"{nombre_completo} no trabaja aquí."


# Caso de uso:
empleados_ejemplo = [{"nombre": "Ana Pérez", "puesto": "Backend"}]
print("32. Buscar puesto:", buscar_puesto("Ana Pérez", empleados_ejemplo))
print("32. Buscar puesto inexistente:", buscar_puesto("Juan Gómez", empleados_ejemplo))


# ---------------------------------------------------------------------
# 33. ENUNCIADO:
# Crea una función lambda que sume elementos correspondientes de dos
# listas dadas.
# ---------------------------------------------------------------------
# Resolución: usamos map con una lambda que suma dos valores, y list() para convertir el resultado en lista.
# =====================================================================

sumar_listas = lambda l1, l2: list(map(lambda a, b: a + b, l1, l2))


# Caso de uso:
print("33. Sumar listas:", sumar_listas([1, 2, 3], [10, 20, 30]))


# ---------------------------------------------------------------------
# 34. ENUNCIADO:
# Crea la clase Arbol. Define un árbol genérico con un tronco y ramas
# como atributos. Métodos disponibles: crecer_tronco, nueva_rama,
# crecer_ramas, quitar_rama, info_arbol.
# ---------------------------------------------------------------------
# Resolución: __init__ es el constructor: se ejecuta al crear el objeto y
# define sus atributos iniciales (self.tronco, self.ramas).
# Cada método usa "self" para acceder/modificar esos atributos.
# =====================================================================

class Arbol:
    def __init__(self):
        self.tronco = 1
        self.ramas = []

    def crecer_tronco(self):
        self.tronco += 1

    def nueva_rama(self):
        self.ramas.append(1)

    def crecer_ramas(self):
        self.ramas = [longitud + 1 for longitud in self.ramas]

    def quitar_rama(self, posicion):
        if 0 <= posicion < len(self.ramas):
            self.ramas.pop(posicion)
        else:
            print("Posición de rama no válida.")

    def info_arbol(self):
        return {
            "tronco": self.tronco,
            "numero_ramas": len(self.ramas),
            "longitudes_ramas": self.ramas,
        }


# Caso de uso:
a = Arbol()
a.crecer_tronco()
a.nueva_rama()
a.crecer_ramas()
a.nueva_rama()
a.nueva_rama()
a.quitar_rama(2)
print("34. Info árbol:", a.info_arbol())


# ---------------------------------------------------------------------
# 35. ENUNCIADO:
# Crea la clase UsuarioBanco. Representa a un usuario de un banco con
# su nombre, saldo y si tiene o no cuenta corriente. Métodos:
# retirar_dinero, transferir_dinero, agregar_dinero.
# ---------------------------------------------------------------------
# Resolución: cada método lanza un error (raise) si la operación no es
# posible, y quien use la clase decide si lo captura con try/except.
# Detalle importante: si el usuario tiene cuenta_corriente (True),
# se le permite quedar en negativo (descubierto); si no, no puede
# retirar más de lo que tiene.
# =====================================================================

class UsuarioBanco:
    def __init__(self, nombre, saldo, cuenta_corriente):
        self.nombre = nombre
        self.saldo = saldo
        self.cuenta_corriente = cuenta_corriente

    def retirar_dinero(self, cantidad):
        if cantidad > self.saldo and not self.cuenta_corriente:
            raise ValueError(f"Fondos insuficientes para retirar {cantidad}.")
        self.saldo -= cantidad

    def agregar_dinero(self, cantidad):
        self.saldo += cantidad

    def transferir_dinero(self, otro_usuario, cantidad):
        try:
            self.retirar_dinero(cantidad)
            otro_usuario.agregar_dinero(cantidad)
        except ValueError as error:
            print(f"Error en la transferencia: {error}")


# Caso de uso:
alicia = UsuarioBanco("Alicia", 100, True)
bob = UsuarioBanco("Bob", 50, True)
bob.agregar_dinero(20)
bob.transferir_dinero(alicia, 80)
alicia.retirar_dinero(50)
print(f"35. Saldo Alicia: {alicia.saldo}, Saldo Bob: {bob.saldo}")


# ---------------------------------------------------------------------
# 36. ENUNCIADO:
# Crea una función llamada procesar_texto. Procesa un texto según la
# opción especificada: contar_palabras, reemplazar_palabras o
# eliminar_palabra.
# ---------------------------------------------------------------------
# Resolución: procesar_texto recibe un número variable de argumentos con
# *args, y según la "opcion" llama a una función distinta.
# =====================================================================

def contar_palabras(texto):
    palabras = texto.split()
    conteo = {}
    for palabra in palabras:
        conteo[palabra] = conteo.get(palabra, 0) + 1
    return conteo


def reemplazar_palabras(texto, palabra_original, palabra_nueva):
    return texto.replace(palabra_original, palabra_nueva)


def eliminar_palabra(texto, palabra):
    palabras = texto.split()
    palabras_filtradas = [p for p in palabras if p != palabra]
    return " ".join(palabras_filtradas)


def procesar_texto(texto, opcion, *args):
    if opcion == "contar":
        return contar_palabras(texto)
    elif opcion == "reemplazar":
        return reemplazar_palabras(texto, *args)
    elif opcion == "eliminar":
        return eliminar_palabra(texto, *args)
    else:
        return "Opción no válida."


# Caso de uso:
texto_ejemplo = "hola mundo hola python mundo"
print("36. Contar:", procesar_texto(texto_ejemplo, "contar"))
print("36. Reemplazar:", procesar_texto(texto_ejemplo, "reemplazar", "hola", "adios"))
print("36. Eliminar:", procesar_texto(texto_ejemplo, "eliminar", "mundo"))


# ---------------------------------------------------------------------
# 37. ENUNCIADO:
# Genera un programa que nos indique si es de noche, de día o de tarde
# según la hora proporcionada por el usuario.
# ---------------------------------------------------------------------
# Resolución: usamos condicionales para determinar el momento del día según la hora.
# =====================================================================

def momento_del_dia(hora):
    if not (0 <= hora < 24):
        return "Hora no válida. Debe estar entre 0 y 23."
    if 6 <= hora < 12:
        return "día"
    elif 12 <= hora < 20:
        return "tarde"
    else:
        return "noche"


# Caso de uso:
print("37. Momento del día (15h):", momento_del_dia(15))


# ---------------------------------------------------------------------
# 38. ENUNCIADO:
# Escribe un programa que determine qué calificación en texto tiene un
# alumno según su calificación numérica. Reglas: 0-69 insuficiente,
# 70-79 bien, 80-89 muy bien, 90-100 excelente.
# ---------------------------------------------------------------------
# Resolución: usamos condicionales para determinar el texto según la nota.
# =====================================================================

def calificacion_texto(nota):
    if not (0 <= nota <= 100):
        return "nota fuera de rango"
    if 0 <= nota <= 69:
        return "insuficiente"
    elif 70 <= nota <= 79:
        return "bien"
    elif 80 <= nota <= 89:
        return "muy bien"
    elif 90 <= nota <= 100:
        return "excelente"
    else:
        return "nota fuera de rango"


# Caso de uso:
print("38. Calificación de 85:", calificacion_texto(85))


# ---------------------------------------------------------------------
# 39. ENUNCIADO:
# Escribe una función que tome dos parámetros: figura (una cadena que
# puede ser "rectangulo", "circulo" o "triangulo") y datos (una tupla
# con los datos necesarios para calcular el área de la figura).
# ---------------------------------------------------------------------
# Resolución: "datos" es una tupla cuyo contenido depende de la figura:
#   rectangulo -> (base, altura)
#   circulo    -> (radio,)
#   triangulo  -> (base, altura)
# =====================================================================

def calcular_area(figura, datos):
    if figura == "rectangulo":
        base, altura = datos
        return base * altura
    elif figura == "circulo":
        radio = datos[0]
        return 3.14159 * radio ** 2
    elif figura == "triangulo":
        base, altura = datos
        return (base * altura) / 2
    else:
        return "Figura no reconocida."


# Caso de uso:
print("39. Área rectángulo:", calcular_area("rectangulo", (4, 5)))
print("39. Área círculo:", calcular_area("circulo", (3,)))


# ---------------------------------------------------------------------
# 40. ENUNCIADO:
# Escribe un programa en Python que utilice condicionales para
# determinar el monto final de una compra en una tienda en línea,
# después de aplicar un descuento (precio original, cupón opcional,
# aplicar descuento si el cupón es válido, mostrar precio final).
# ---------------------------------------------------------------------
# Resolución: pedimos al usuario el precio y si tiene cupón. Si tiene, pedimos el valor del cupón y lo restamos al precio original. Si no tiene cupón, el precio final es el original.
# =====================================================================

def calcular_compra():
    precio = float(input("Precio original del artículo: "))
    tiene_cupon = input("¿Tienes un cupón de descuento? (sí/no): ").strip().lower()

    if tiene_cupon == "sí" or tiene_cupon == "si":
        valor_cupon = float(input("Valor del cupón de descuento: "))
        if valor_cupon > 0:
            precio_final = precio - valor_cupon
        else:
            print("Cupón no válido, no se aplica descuento.")
            precio_final = precio
    else:
        precio_final = precio

    print(f"Precio final de la compra: {precio_final}")

# Caso de uso:
calcular_compra()