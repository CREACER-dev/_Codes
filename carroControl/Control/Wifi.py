import network
import time
from config_wifi import WIFI_SSID, WIFI_PASSWORD

print("Conectando al Wifi ", end="")
sta_if = network.WLAN(network.STA_IF)
sta_if.active(True)

def conectar():
    sta_if
    sta_if.connect(WIFI_SSID, WIFI_PASSWORD)
    while not sta_if.isconnected():
        print(".", end="")
        time.sleep(1)
    print("\nÉxito!!")
    
def redesDisponibles():
    redes = sta_if.scan()
    print("\n")
    print("-----------------------------------------------------------------------------------------------------------")
    print(" {:<30}| {:<10}| {:<10}| {:<10}| {:<10}".format("SSID", "Channel", "Rssi", "AuthMode", "Otro"))
    print("-----------------------------------------------------------------------------------------------------------")
    for ssid, bssid, channel, rssi, authmode, otro in redes:
        print(" {:<30}| {:<10}| {:<10}| {:<10}| {:<10}".format(ssid.decode(), str(channel), str(rssi), str(authmode), str(otro)))
    print("-----------------------------------------------------------------------------------------------------------")
        
redesDisponibles()