#from tm1637 import TM1637
from machine import Pin,ADC
from utime import sleep_ms
import time

#tm = TM1637(clk=Pin(2), dio=Pin(5))

btn = Pin(32, Pin.IN, Pin.PULL_UP)
led = Pin(2, Pin.OUT)
vertical=ADC(34)
vertical.atten(ADC.ATTN_11DB)   # para calibrar de 0 a 3.6v
vertical.width(ADC.WIDTH_12BIT) # establecer resolución
horizontal=ADC(35)
horizontal.atten(ADC.ATTN_11DB)   # para calibrar de 0 a 3.6v
horizontal.width(ADC.WIDTH_12BIT) # establecer resolución

while (1):
    print("Vertical: ", vertical.read(), "Horizontal: ", horizontal.read(), "Switch: ", btn.value())
    if btn.value() == 0: led.value(1)
    else: led.value(0)
    sleep_ms(100)