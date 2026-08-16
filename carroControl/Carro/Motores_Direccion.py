from machine import Pin
import time

class mDir:
    
    enable = None
    in1 = None
    in2 = None
    
    def __init__(self, enable, in1, in2):
        self.enable = Pin(int(enable), Pin.OUT)
        self.in1 = Pin(int(in1), Pin.OUT)
        self.in2 = Pin(int(in2), Pin.OUT)
        
    def pos1(self): # AVANZAR / DERECHA
        self.in1.value(False)
        self.in2.value(True)
        self.enable.value(True)

    def pos2(self): # RETROCEDER / IZQUIERDA
        self.in1.value(True)
        self.in2.value(False)
        self.enable.value(True)

    def detener(self):
        self.enable.value(False)
        self.in1.value(False)
        self.in2.value(False)
        
    def secuenciaInicio(self):
        time.sleep(1)
        self.pos1()
        time.sleep(1)
        self.detener()
        time.sleep(1)
        self.pos2()
        time.sleep(1)
        self.detener()
        time.sleep(1)
