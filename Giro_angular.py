from machine import Pin, PWM
import utime
#from neopixel import NeoPixel

buffer = [Pin(Pin(12), Pin.OUT), Pin(Pin(14), Pin.OUT), Pin(Pin(27), Pin.OUT), Pin(Pin(26), Pin.OUT), Pin(Pin(25), Pin.OUT), Pin(Pin(33), Pin.OUT), Pin(Pin(32), Pin.OUT), Pin(Pin(23), Pin.OUT), Pin(Pin(22), Pin.OUT), Pin(Pin(21), Pin.OUT), Pin(Pin(19), Pin.OUT), Pin(Pin(18), Pin.OUT)]
servo = PWM(Pin(13), freq = 50)
def map(x):
    return int((x - 0) * (125 - 25) / (180 - 0) + 25)

def buffer_signal(sentido = 0):
    x = 0
    while x != 2:
        if sentido == 0:
            for i in range(0, len(buffer)): #Derecha
                buffer[(len(buffer)-1)-i].value(1)
                utime.sleep_ms(20)
                buffer[(len(buffer)-1)-i].value(0)
        elif sentido == 1:
            for i in range(0, len(buffer)): buffer[i].value(1)
            utime.sleep_ms(100)
            for i in range(0, len(buffer)): buffer[i].value(0)
            utime.sleep_ms(100)
            for i in range(0, len(buffer)): buffer[i].value(1)
            utime.sleep_ms(100)
            for i in range(0, len(buffer)): buffer[i].value(0)
        else:
            for i in range(0, len(buffer)): #Izquierda
                buffer[i].value(1)
                utime.sleep_ms(20)
                buffer[i].value(0)
        x += 1

def main():
    for i in range(0, len(buffer)): buffer[i].value(0)
    m = map(0)
    servo.duty(m)
    angulo = 0
    utime.sleep(2)
    while True:
        angulo = 180
        servo.duty(map(angulo))
        print("Angulo", angulo, "resolución", m)
        if map(angulo) > m: buffer_signal()
        elif map(angulo) == m: buffer_signal(1)
        else: buffer_signal(2)
        m = map(angulo)
        utime.sleep(1.5)
        angulo = 0
        servo.duty(map(angulo))
        print("Angulo", angulo, "resolución", m)
        if map(angulo) > m: buffer_signal()
        elif map(angulo) == m: buffer_signal(1)
        else: buffer_signal(2)
        m = map(angulo)
        utime.sleep(1.5)
if __name__=="__main__":
    main()