#sintaxis de una funcion

#Encabezado - def nombre_funcion(parametros): -  define el nombre y el que recibe.

#Cuerpo - las lineas de codigo  indentadas que ejecutan la logica de la funcion.

#parametros - Los datos que la funcion recibe para trabajo (pueden ser cero, uno o varios)

#Retorno - la setencia return valor que entrega el resultado de vuelta.

def calcular_promedio(nota1, nota2, nota3): #Encabezado de mi funcion
    suma = nota1 + nota2 + nota3  #cuerpo de la funcion
    promedio = suma / 3
    return promedio   #Retorno

resultado = calcular_promedio(8.0, 9.0, 7.0)
print(f"promedio: {resultado:.2f}")

##Tu turno: Modifica la función para que reciba 4 calificaciones en lugar de 3, y ajusta el cálculo del promedio correctamente.

def calcular_promedio(nota1, nota2, nota3, nota4): #Encabezado de mi funcion
    suma = nota1 + nota2 + nota3 + nota4 #cuerpo de la funcion
    promedio = suma / 4
    return promedio   #Retorno

resultado = calcular_promedio(8.0, 9.0, 7.0, 10.0)
print(f"promedio: {resultado:.2f}")

#
def mostrar_bienvenida():
    print("=== Sistema de calificaciones ===")  #sin parametros

    def calcular_iva(precio, tasa=0.16): #parametro con valor por defecto
        return precio * (1 + tasa)
    
    mostrar_bienvenida()

    total1 = calcular_iva(100)
    print(f"Total con iva por defecto: ${total1:.2f}")  #Usando un valor por defecto de tasa

    # 

    total12 = calcular_iva(100, 0.08)    #Especificando una tasa diferente
    print(f"Total con IVA especial: ${total:.2f}" )

#Tu turno: Escribe una función calcular_descuento(precio, porcentaje=10) que calcule el precio 
#final con descuento. Pruébala una vez sin especificar el porcentaje y otra vez con un porcentaje distinto.

def calcular_descuento(precio, porcentaje=10):
    descuento = precio * (porcentaje / 100)
    return precio - descuento

precio_prueba = 150
resultado1 = calcular_descuento(precio_prueba)
print("Precio con descuento del 10% (por defecto):" resultado1)

resultado2 = calcular_descuento(precio_prueba, 25)
print("Precio con descuento del 25%:" resultado2)


