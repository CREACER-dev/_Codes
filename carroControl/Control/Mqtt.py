from umqtt.simple import MQTTClient
import time
import display

class mqtt:
    def __init__(self, MQTT_CLIENT_ID, MQTT_BROKER, topic_pub, MQTT_USER = "", MQTT_PASSWORD = ""):
        self.MQTT_CLIENT_ID = MQTT_CLIENT_ID #"carro"
        self.MQTT_BROKER = MQTT_BROKER#"broker.hivemq.com"
        self.MQTT_USER = MQTT_USER #""
        self.MQTT_PASSWORD = MQTT_PASSWORD #""
        self.topic_pub = topic_pub #"cristianUMB/carro"
        self.client = None
        self.mensaje = None

    def conectar(self):
        print("Conectando a servidor MQTT...")
        self.client = MQTTClient(self.MQTT_CLIENT_ID, self.MQTT_BROKER, user = self.MQTT_USER, password = self.MQTT_PASSWORD)
        self.client.set_callback(self.recibirMensaje)
        self.client.connect()
        print("Conectado")
        self.client.subscribe(self.topic_pub)
        print("Subscrito a: " + self.topic_pub)

    def publicar(self, mensaje: str):
        print(f"Valor publicado en el topi {self.topic_pub}: {mensaje}")
        self.client.publish(self.topic_pub, str(mensaje))
        
    def recibirMensaje(self, topic, msg):
        print(f"Mensaje recibido:\n Topic: {topic.decode()}\n Msg: {msg.decode()}")
        self.mensaje = msg.decode()
        
    def esperarMensaje(self):
        self.client.wait_msg()
        return self.mensaje
        
    def revisarMensajes(self):
        self.client.check_msg()