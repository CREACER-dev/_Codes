from Mqtt import mqtt
from Motores_disparos import motor
from Motores_Direccion import mDir
from machine import Timer
import Wifi
import time
import ujson
# {"aC": 0, "mH": "dir1", "mV": "dir2", "mD": "pos1", "mT": "dete"}

from machine import Pin

flag = True
tempH = None
tempV = None

pilot = Pin(2, Pin.OUT)

mqttControl = mqtt("carro", "broker.hivemq.com", "cristianUMB/control")
motorH = motor(32)
motorV = motor(33)
motorD = mDir(25, 26, 27)
motorT = mDir(13, 14, 12)

motorD.secuenciaInicio()
motorT.secuenciaInicio()

Wifi.conectar()
mqttControl.conectar()

while True:
    mqttControl.msgRecibido = False
    mensaje = mqttControl.revisarMensajes()
    if mqttControl.msgRecibido:
        datos = ujson.loads(mensaje)
        
        # RECIBIENDO DATOS DE LOS MOTORES DE CAÑÓN
        if tempH == datos["mH"] and datos["mH"] != "center": motorH.multi += 1
        else: motorH.multi = 1
        if tempV == datos["mV"] and datos["mV"] != "center": motorV.multi += 1
        else: motorV.multi = 1
        time.sleep_ms(25)
                
        # RECIBIENDO DATOS DEL MOTOR DELANTERO
        if datos["mD"] == "dir1": motorD.pos1()
        elif datos["mD"] == "dir2": motorD.pos2()
        else: motorD.detener()
        tempD = datos["mD"]
        time.sleep_ms(25)
        
        # RECIBIENDO DATOS DEL MOTOR TRASERO
        if datos["mT"] == "dir1": motorT.pos1()
        elif datos["mT"] == "dir2": motorT.pos2()
        else: motorT.detener()
        tempT = datos["mT"]
        time.sleep_ms(25)
        
        # RECIBIENDO INFORMACIÓN DE BOTÓN CAÑON
        if datos["caB"] == 1:
            motorH.multi = 90
            motorV.multi = 90
        time.sleep_ms(25)
        
        tempH = datos["mH"]
        tempV = datos["mV"]
        motorH.recibir(datos["mH"])
        motorV.recibir(datos["mV"])
    else:
        motorD.detener()
        motorT.detener()
        time.sleep_ms(50)
    
    pilot.value(flag)
    flag = False if flag == True else True