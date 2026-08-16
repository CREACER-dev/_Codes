from machine import Pin, ADC
from Mqtt import mqtt
from Joystick import joystick
from pruebaMotorAngular import motor
import Wifi
import validacion
import time
import display
import ujson

# {"aC": 0, "mH": "dir1", "mV": "dir2", "mD": "et", "mT": "pos"}

flag = True
pilot = Pin(2, Pin.OUT)

jControl = joystick(35, 34, 25)
jCanion = joystick(33, 32, 26)

mqttControl = mqtt("control", "broker.hivemq.com", "cristianUMB/control")

Wifi.conectar()
mqttControl.conectar()

while True:
    tempH = validacion.validacion(True, jControl.leerX())
    tempV = validacion.validacion(False, jControl.leerY())
    tempD = validacion.validacion(True, jCanion.leerX())
    tempT = validacion.validacion(False, jCanion.leerY())
    
    if tempH != "center" or tempV != "center" or tempD != "center" or tempT != "center" or jControl.leerButton() != 1 or jCanion.leerButton() != 1:
        datos = {
            "coB": 0 if jControl.leerButton() == 1 else 1,
            "mH": validacion.validacion(False, jCanion.leerX()),
            "mV": validacion.validacion(False, jCanion.leerY()),
            "caB": 0 if jCanion.leerButton() == 1 else 1,
            "mD": validacion.validacion(True, jControl.leerX()),
            "mT": validacion.validacion(True, jControl.leerY())
            }
        mensaje = ujson.dumps(datos)
        mqttControl.publicar(mensaje)
    pilot.value(flag)
    flag = False if flag == True else True
    time.sleep_ms(150)