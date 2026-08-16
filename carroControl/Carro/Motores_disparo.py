from machine import Pin, PWM

class motor:
    pos = 90
    multi = 1
    
    def __init__(self, pin):
        self.motor = PWM(Pin(pin), freq=50)
        self.mover(self.pos)
        
    def mover(self, angulo):
        duty = int((int(angulo) / 180.0) * 102 + 26)
        self.motor.duty(duty)
    
    def recibir(self, dir: str):
        if self.multi > 4: self.multi = 3
        if dir == "dir1" and self.pos < 180: # DERECHA / ARRIBA
            self.pos += 5 * self.multi
            if self.pos > 180: self.pos = 180
            #self.mover(self.pos)
        elif dir == "dir2" and self.pos > 0: # IZQUIERDA / ABAJO
            self.pos -= 5 * self.multi
            if self.pos < 0: self.pos = 0
            #self.mover(self.pos)