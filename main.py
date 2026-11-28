# Wokwi simulation: Raspberry Pi Pico + DHT22
# Assignment hardware target: DHT11. See main_dht11.py for physical DHT11.
from machine import Pin
from time import sleep
import dht

sensor = dht.DHT22(Pin(15))

print("WEATHER STATION STARTED")
print("Wokwi simulated sensor: DHT22")
print("--------------------------------")

while True:
    try:
        sensor.measure()
        print("Temperature: {:.1f} °C".format(sensor.temperature()))
        print("Humidity: {:.1f} %".format(sensor.humidity()))
        print("--------------------------------")
    except OSError as error:
        print("Sensor read failed:", error)
    sleep(2)
