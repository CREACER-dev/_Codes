import network, time, random
from machine import Pin, Timer
from umqtt.simple import MQTTClient
from config_wifi import WIFI_SSID, WIFI_PASSWORD

temporizador = Timer(0)
prev_weather = 0

flash = Pin(4, Pin.OUT)
flash.value(1)

MQTT_CLIENT_ID = "carro"
MQTT_BROKER = "broker.hivemq.com"
MQTT_USER = ""
MQTT_PASSWORD = ""
topic_pub = "cristianUMB/carro"

print("Conectando al Wifi ", end="")
sta_if = network.WLAN(network.STA_IF)
sta_if.active(True)
sta_if.connect(WIFI_SSID, WIFI_PASSWORD)
while not sta_if.isconnected():
    print(".", end="")
    time.sleep(1)
print("\nÉxito!!")

print("Conectando a servidor MQTT...")
client = MQTTClient(MQTT_CLIENT_ID, MQTT_BROKER, user = MQTT_USER, password = MQTT_PASSWORD)
client.connect()
print("Conectado")
prev_weather = ""

def desborde (Timer):
    global prev_weather
    mensaje = str(random.randint(0, 100))
    if mensaje != prev_weather:
        print("Valor publicado en el topi {}: {}".format(topic_pub, mensaje))
        client.publish(topic_pub, mensaje)
        prev_weather = mensaje
        
temporizador.init(period = 1000, mode = Timer.PERIODIC, callback = desborde)

while True:
    pass
    print("Esperando")
    client.wait_msg()