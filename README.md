# Weather Station Using Raspberry Pi Pico and DHT11

**Student:** Pritam Das  
**Assignment:** Question 2, Option 1 — Develop a weather station to measure temperature and humidity using a Raspberry Pi and DHT11 sensor.

## Project status and hardware note

This repository contains:
- A Wokwi Raspberry Pi Pico simulation using the built-in **DHT22** part.
- A separate MicroPython program for a **physical DHT11** sensor connected to Raspberry Pi Pico.
- Circuit configuration, setup instructions, and an assignment report draft.

**Important:** The Wokwi simulation uses DHT22, not DHT11. Do not describe the simulated sensor as DHT11. The DHT22 simulation demonstrates the Pico wiring and software workflow, but it does not verify DHT11 accuracy. Confirm with your instructor whether the simulator substitute is acceptable, or demonstrate the physical DHT11.

## Wokwi simulation wiring (DHT22)
| DHT22 pin | Raspberry Pi Pico |
|---|---|
| VCC | 3V3 |
| SDA / DATA | GP15 |
| NC | Not connected |
| GND | GND |

A 10 kΩ pull-up resistor is connected between DATA and 3V3. Some sensor modules already include a pull-up resistor.

## Run the Wokwi simulation
1. Open [Wokwi](https://wokwi.com/).
2. Create a **Raspberry Pi Pico → MicroPython** project.
3. Replace the project's `diagram.json` with this repository's `diagram.json`.
4. Replace `main.py` with this repository's `main.py`.
5. Start the simulation and inspect the MicroPython console.

## Physical DHT11 wiring
| DHT11 pin | Raspberry Pi Pico |
|---|---|
| VCC | 3V3 |
| DATA | GP15 |
| NC | Not connected (4-pin bare sensor only) |
| GND | GND |

Use a 4.7 kΩ–10 kΩ pull-up between DATA and 3V3 if required by the sensor/module. Check the pin order printed on your particular sensor/module before wiring.

Use `main_dht11.py` with a physical DHT11.

## Accuracy evaluation
A simulation cannot establish physical sensor accuracy. Compare repeated DHT11 readings with calibrated thermometer and hygrometer readings under stable conditions.

- Absolute temperature error = |DHT11 temperature − reference temperature|
- Absolute humidity error = |DHT11 humidity − reference humidity|
- Mean absolute error (MAE) = sum of absolute errors / number of observations

Record readings at the same time and location. State the reference instrument and its accuracy in the report.

## Improvements
1. Compare with calibrated reference instruments.
2. Take repeated readings and calculate mean error.
3. Keep the sensor away from direct sunlight, heaters, fans, and moisture.
4. Use stable 3.3 V power and secure connections.
5. Allow the sensor to stabilise before recording.
6. Handle failed/invalid readings in software.
7. Respect the DHT sensor's minimum sampling interval.

See [REPORT_DRAFT.md](REPORT_DRAFT.md) for the assignment write-up.
