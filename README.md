# _Codes — Prácticas de MicroPython (ESP32)

Colección de laboratorios de la universidad en MicroPython para placas ESP32.

## Contenido

| Carpeta / archivo | Qué es |
|---|---|
| `carroControl/Carro/` | Código del carro: motores de dirección y disparo, pantalla LCD, WiFi y MQTT |
| `carroControl/Control/` | Código del mando: joystick, display, validación, WiFi y MQTT |
| `canion.py` | Cañón controlado por MQTT |
| `Galaga.py`, `animacion.py`, `pantalla.py` | Prácticas de matriz de LEDs |
| `Giro_angular.py`, `Giro_continuo.py` | Control de servomotores |
| `ConversionBases.py`, `lab2.py`, `Lab3_Arquitectura.py` | Ejercicios de arquitectura |

El carro y el mando se comunican por MQTT a través del broker público
`broker.hivemq.com`, en el tema `cristianUMB/carro`.

## Antes de usarlo: configurar el WiFi

Las credenciales **no están en el repositorio** a propósito. Para que funcione:

1. Copia `config_wifi.example.py` y renómbralo a `config_wifi.py`.
2. Escribe dentro el nombre y la contraseña de tu red.
3. Coloca una copia en cada carpeta que se cargue a un ESP32
   (`carroControl/Carro/` y `carroControl/Control/`), porque cada placa
   recibe sus archivos por separado.

`config_wifi.py` está en `.gitignore`, así que tus credenciales nunca
se suben al repositorio.
