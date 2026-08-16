from machine import Pin, PWM

servo = PWM(Pin(12), freq=50)  # PWM en GPIO 14

def set_speed_us(pulse_us):
    duty = int(pulse_us * 1023 / 20000)  # Mapea microsegundos a duty (0–1023)
    servo.duty(duty)
    return duty

print("1000 - 1400 → Giro derecha")
print("1500         → STOP")
print("1600 - 2000 → Giro izquierda")

while True:
    try:
        velocidad = float(input("Ingresa pulso en µs (1000–2000): "))
        if 1000 <= velocidad <= 2000:
            dc = set_speed_us(velocidad)
            print("Duty cycle:", dc)
        else:
            print("Valor fuera de rango (1000–2000 µs)")
    except:
        print("Entrada inválida")