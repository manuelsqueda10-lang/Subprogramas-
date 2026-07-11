#Que es un subprogrma?
# un subprogrmama es unbloque de codigo independiente
#con su nombre propio, que se realiza una tarea especificay puede ser invocado
#desde cualquier parte del programa principal, las veces necesarias.

#Funciones y procedimientos
#funcion: subprograma que siempre regresa un valor al punto donde fue llamado
#usando la sentencia return, se usa cuando necesitas un resultado para seguir trabajando.

#procedimiento: subprograma que realiza una accion (mostrar algo, modificar datos, guardar informacion)
#pero no necesita regresar un valor utilizabla. se usa cuando el objeto es ejecuyar una tarea
#y no obyener datos

#def
#public static int sumar(inta, int b)(return a + b)
"""
def calcular_area_rectangulo(base, altura):
    area = base * altura
    return area

def mostrar_resultado(nombre, area):
    print(f"El area de {nombre} es {area} m2")

#uso de ambos subprogramas
resultado = calcular_area_rectangulo(45, 56)
mostrar_resultado("el terreno", resultado)
"""
#escribe
""" 
def saludar(nombre):
    saludo = nombre  + " Bienvenido al mundo"
    return saludo

def es_mayor_edad(edad):
    if edad >= 18:
        return True
    else:
        return False
    

nombre_usuario = input("Tu nombre: ")
edad_usuario = int(input("Tu edad: "))

print(saludar(nombre_usuario))
print("Eres mayor de edad: ", es_mayor_edad(edad_usuario))

#el error de no usar retunr

def calcular_doble(numero):
    doble = numero * 2
    print(doble)

resultado = calcular_doble(10)
print(resultado)
"""
#Corrige el Ejercicio 2 area que calcular_doble regrese el valor correctamente
#con return, y que sea el print(resultado) el que se encargue de mostrarlo.
"""
def calcular_doble(numero):
    doble = numero * 2
    return doble

resultado = calcular_doble(10)
print(resultado)
"""
#sintaxis de una funcion

#encabezado - def nombre_funcion(parametros):
#define el nombre y que recibe.

#cuerpo - las lineas de codigo indentadas que ejecutan la logica de la funcion.

#parametros - los datos que la funcion recibe para trabajo(pueden ser cero , uno o varios)
 
# retorno - la sentencia return valor que entrega el resultado de vuelta.   



def calcular_promedio(nota1, nota2, nota3, nota4):#encabezado de mi funcion 
    suma = nota1 + nota2 + nota3 + nota4#cuerpo
    promedio = suma / 4
    return promedio

resultado = calcular_promedio(5.6, 8.3, 9.7, 7.7)
print(f"El promedio es:  {resultado:.2f}")


def mostrar_bienvenida():#parametro sin valor
    print("===Sistema de calificaciones===")

def calcular_iva(precio, tasa=0.16):#parametro con valor por defecto
    return precio * (1 + tasa)

mostrar_bienvenida()
total1 = calcular_iva(100)
print(f"Total con iva por defecto: $ {total1:.2f}")#usando el valor por defecto

total2 = calcular_iva(100, 0.08)#especificando una tasa diferente
print(f"Total con iva especial: $ {total2:.2f}")

#Escribe una función calcular_descuento(precio, porcentaje=10)
#que calcule el precio final con descuento.
# Pruébala una vez sin especificar el porcentaje y otra vez con un porcentaje distinto.
def calcular_descuento(precio, descuento=0.10):
    return precio * (1 - descuento)
valor_descuento = calcular_descuento(100)
print(f"Valor de descuento: $ {valor_descuento:.2f}")



