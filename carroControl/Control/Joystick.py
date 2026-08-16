from machine import Pin, ADC
import display

class joystick:
    def __init__(self, jX, jY, button):
        self.jX = ADC(Pin (jX))
        self.jX.atten(ADC.ATTN_11DB)
        self.jX.width(ADC.WIDTH_12BIT)
        
        self.jY = ADC(Pin (jY))
        self.jY.atten(ADC.ATTN_11DB)
        self.jY.width(ADC.WIDTH_12BIT)
        
        self.button = Pin(button, Pin.IN, Pin.PULL_UP)
        
    def leerX(self):
        return self.jX.read_u16()
    
    def leerY(self):
        return self.jY.read_u16()
    
    def leerButton(self):
        return self.button.value()