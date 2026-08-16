def validacion(var):
    cadena = "0123456789abcdefghijklmnopqrstuvwxyz"
    aux = 0
    for i in var:
        if aux <= cadena.find(i):
            aux = cadena.find(i) + 1
    return aux

def convert_decimal_otra(num, baseConvert):
    conversion = []
    entero = num
    while int(entero) // int(baseConvert) != 0:
        conversion += [int(entero) % int(baseConvert)]
        entero = int(entero) // int(baseConvert)
    else:
        conversion += [int(entero) % int(baseConvertir)]
    return conversion[::-1]

def convert_otras_decimal(num, bas):
    cadena = "0123456789abcdefghijklmnopqrstuvwxyz"
    decimal = 0
    temp = len(num) - 1
    for i in num:
        decimal += cadena.find(i)*(int(bas)**temp)
        temp -= 1
    return decimal

def convert_binario_ascii(binario):
    eqAscii = ""
    aux = 0
    if len(binario)%8 != 0:
        eqAscii += chr(convert_otras_decimal(binario[aux:len(binario)%8], 2))
        aux = len(binario)%8
    for i in range(0, len(binario)//8):
        eqAscii += chr(convert_otras_decimal(binario[aux:aux + 8], 2))
        aux += 8
    return eqAscii

def constructor(lista):
    cadena = "0123456789abcdefghijklmnopqrstuvwxyz"
    numeroFinal = ""
    for i in lista:
        numeroFinal += cadena[i]
    return numeroFinal

#=========== MAIN ==========================================================================

while True:
    while True:
        numero = input("Ingresa un número: ")
        base = input("¿En qué base numérica se encuentra?: ")
        if int(base) < validacion(numero):
            print(f"{numero} probablemente esté en base {validacion(numero)}, corrija la base ingresada.")
        else: break
    baseConvertir = input("Ingresa la base a la que lo quieres convertir: ")
    print("\nEquivalente binario: " + constructor(convert_decimal_otra(convert_otras_decimal(numero, base), 2)))
    print("Representación Ascii: " + convert_binario_ascii(constructor(convert_decimal_otra(convert_otras_decimal(numero, base), 2))))
    print("Equivalente base " + str(baseConvertir) + ": " + constructor(convert_decimal_otra(convert_otras_decimal(numero, base), baseConvertir)) + "\n")
