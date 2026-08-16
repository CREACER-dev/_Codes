from machine import Pin, I2C
import ssd1306
import math
import time

buttonUp = Pin(14, Pin.IN, Pin.PULL_DOWN)
buttonDown = Pin(27, Pin.IN, Pin.PULL_DOWN)

i2c = I2C(0, scl=Pin(12), sda=Pin(13))
pantalla = ssd1306.SSD1306_I2C(128, 64, i2c)
pantalla.fill(0)

buffer = []
totalLineas = 0
pos = 0
mov = 0

def recibirMensaje(mensaje):
    mensaje = mensaje.strip()
    buffer.append(str(mensaje))
    imprimir()

def imprimir(variable = 15, separador = "-", tipo = 0):
    global totalLineas
    temp = 0
    pantalla.fill(0)
    if tipo == 0:
        aux = 0
        for j in range(len(buffer) - 1, -1, -1):
            divisor = ""
            msjTemp = buffer[j]
            sobrante = len(msjTemp) % variable
            veces = math.ceil(len(msjTemp) / variable)
            for i in range(0, veces):
                pantalla.text(msjTemp[:(variable if i < veces else sobrante)], 0, (9*aux) + pos, 1)
                msjTemp = msjTemp[(variable if i < veces else sobrante):].strip()
                sobrante = len(msjTemp) % variable
                aux += 1
                temp += 1
            for k in range(0, variable):
                divisor += separador
            pantalla.text(divisor, 0, (9*aux) + pos, 1)
            aux += 1
            temp += 1
    totalLineas = temp
    if totalLineas > 7: barraNavegacion()
    pantalla.show()
    
def barraNavegacion():
    tam = int(60 - (totalLineas - 7))
    if tam < 0: tam = 1
    pantalla.rect(121, 0, 7, 64, 1)
    pantalla.fill_rect(123, 2 - int(mov), 3, tam, 1)
    
def leerBotones():
    global pos, mov
    if buttonUp.value() == 1:
        pos += 9
        mov += ((totalLineas - 7) - 60) / 60 if totalLineas > 60 else 1
        if pos > 0: pos = 0
        if mov > 0: mov = 0
    if buttonDown.value() == 1:
        pos -= 9
        mov -= ((totalLineas - 7) - 60) / 60 if totalLineas > 60 else 1
        if pos < (totalLineas - 7) * (-9): pos = (totalLineas - 7) * (-9)
        if totalLineas < 60:
            if mov < (totalLineas - 7) * (-1): mov = (totalLineas - 7) * (-1)
        else:
            if mov < -60: mov = -60
'''
while True:
    text = input("Ingrese el mensaje: ")
    recibirMensaje(str(text))
    leerBotones()
    print(totalLineas)
    leerBotones()
    imprimir()
    print("Total Lineas:", totalLineas)
    print("Move Barra:", mov)
    time.sleep_ms(100)
'''