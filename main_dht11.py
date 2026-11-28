# Physical hardware version: Raspberry Pi Pico + DHT11
from machine import Pin
from time import sleep
import dht

sensor = dht.DHT11(Pin(15))

print("WEATHER STATION STARTED - DHT11")
print("--------------------------------")

while True:
    try:
        sensor.measure()
        print("Temperature: {} °C".format(sensor.temperature()))
        print("Humidity: {} %".format(sensor.humidity()))
        print("--------------------------------")
    except OSError as error:
        print("Sensor read failed:", error)
    sleep(2)
