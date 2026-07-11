#Un subprograma es un bloque de codigo independiente, 
#funciones y procedimiento.
#funcion: subprograma que siempre regresa un valor al punto donde fue llamado, usando la sentencia return. se usa cuando necesitas un resultado para seguir trabajando con el.
#procedimiento: subprograma que realiza una accion (mostrar algo, modificar datos o guardar informacion)
#pero no necesariamente regresa un valor utilizable. 


#def

#EJERCICIO 1: Funcion vs procedimiento

def calcular_area_rectangulo(base, altura):
    area = base * altura
    return area # <- regresa un valor: es funcion

def mostrar_resultado(nombre, area):
    print(f"El area de{nombre} es {area} m2")#<- no regresa nada :procedimiento

    #uso de ambos subprogramas
resultado = calcular_area_rectangulo(5, 5)
mostrar_resultado("el terreno", resultado)

##FUnciones y procedimientos.
#Función: subprograma que SIEMPRE regresa un valor al punto donde fue llamado, usando la sentencia return.
#Se usa cuando necesitas un resultado para seguir trabajando con el.

#Procedimiento: subprograma que realiza una acción (mostrar algo, modificar datos, guardar informacion),
#pero no necesariamente regresa un valor utilizable. Se usa cuando el objetivo es ejecutar una tarea, no obtener un dato de vuelta.

#funcion

def obtener_iva(precio):
    return precio * 0.16
#procedimiento
def mostrar_mensaje(texto):
    print(f"Aviso: {texto}")

    #uso:
    total_iva = obtener_iva(100)              #se guarda el resultado
    mostrar_mensaje("calculo finalizado")     #solo ejecuta la acción



#Ejercicio 2: El error de no usar return

def calcular_doble(numero):
    doble = numero * 2
    print(doble)

resultado = calcular_doble(10)
print(resultado)

#Tu turno: Corrige el Ejercicio 2 para que calcular_doble regrese 
  #el valor correctamente con return, y que sea el print(resultado) el que se encargue de mostrarlo.

  
def calcular_doble(numero):
    doble = numero * 2
    return doble  #Aquí devolvemos el valor en lugar de imprimirlo

resultado = calcular_doble(10)
print(resultado)  #Ahora este print mostrará el 20 correctamente



#Tu turno: Escribe un procedimiento llamado saludar(nombre) que imprima un saludo personalizado,
#  y una función llamada es_mayor_de_edad(edad) que regrese True o False. Usa ambos en un mini programa.


def saludar (nombre):
    print(f"¡Hola, {nombre}! Bienvenido/a.")

def es_mayor_de_edad(edad):
    return edad >= 18

nombre_usuario = "victor" 
edad_usuario = 20

saludar(nombre_usuario)

if es_mayor_de_edad(edad_usuario):
    print("Eres mayor de edad.")
else:
    print("Eres menor de edad.")        
