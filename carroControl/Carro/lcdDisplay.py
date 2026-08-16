from machine import Pin, I2C
import sh1106

i2c = I2C(0, scl=Pin(15), sda=Pin(14))
pantalla = sh1106.SH1106_I2C(128, 64, i2c)
#pantalla.fill(0)

def prueba(texto: str):
    #global pantalla
    #pantalla.text()
    pass
