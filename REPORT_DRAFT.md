# Assignment Report
## Weather Station Using Raspberry Pi Pico and DHT11 Sensor

### 1. Aim
To measure ambient temperature and relative humidity using a DHT11 sensor connected to a Raspberry Pi Pico.

### 2. Components Required
Raspberry Pi Pico, DHT11 sensor, jumper wires, breadboard (if required), and a 4.7 kΩ–10 kΩ pull-up resistor if the sensor module does not already include one.

### 3. Working Principle
The DHT11 measures ambient temperature and relative humidity and sends digital data through a single data line. The Raspberry Pi Pico reads the sensor through GPIO GP15 using MicroPython's DHT library. The measured values are displayed in the serial console.

### 4. Circuit Connections
- DHT11 VCC → Pico 3V3
- DHT11 DATA → Pico GP15
- DHT11 GND → Pico GND
- NC → Not connected (for a four-pin bare sensor)
- Add a pull-up resistor between DATA and 3V3 if required.

Check the pin order on the actual sensor/module before connecting it.

### 5. Program
Use `main_dht11.py` with a physical DHT11 sensor. The included Wokwi circuit and `main.py` use a DHT22 simulation part. This substitution must be clearly disclosed; the simulation is not a DHT11 accuracy test.

### 6. Accuracy Evaluation
Compare DHT11 readings with calibrated reference thermometer and hygrometer readings in a stable environment. Take simultaneous readings at regular intervals.

Temperature absolute error = |sensor temperature − reference temperature|

Humidity absolute error = |sensor humidity − reference humidity|

Mean absolute error (MAE) = sum of absolute errors / number of observations.

Include the observation table, reference instrument details, and calculated errors in the final report. Do not claim measured accuracy from simulated values.

### 7. Suggested Improvements
1. Compare readings with calibrated reference instruments.
2. Take repeated readings and calculate average values.
3. Keep the sensor away from direct sunlight, heaters, fans, and moisture.
4. Use stable 3.3 V power and secure wiring.
5. Allow the sensor to stabilise before recording.
6. Handle invalid sensor readings in the program.
7. Follow the sensor's minimum sampling interval.

### 8. Conclusion
The project demonstrates temperature and humidity data acquisition using a Raspberry Pi Pico and a DHT sensor. Actual DHT11 accuracy must be evaluated experimentally against calibrated reference instruments.
