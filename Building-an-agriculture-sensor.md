# Building an Agriculture Sensor

<img width="320" align="right" alt="Agriculture sensor in a pipe" src="https://github.com/user-attachments/assets/54a4ca77-29ed-4a6a-8099-c5deec1e62ef" />

A solar powered sensor for soil temperature and moisture, and air temperature and humidity. It uses WiFi, so it suits a garden or anywhere else near infrastructure.

There are two versions:

* **SuperMini** - an ESP32-C3 SuperMini dev board with screw terminals added, powered by the Frugal-IoT [battery pack](https://github.com/mitra42/frugal-iot/wiki/Building-a-battery-pack).
* **Sensor board** - the [Frugal-IoT sensor board V0.4](https://github.com/mitra42/frugal-iot/wiki/Using-Frugal-IoT-Hardware), which has the charger, screw terminals and DS18B20 pull-up built in, so needs no soldering.

The code is [`examples/agri`](https://github.com/mitra42/frugal-iot/tree/main/examples/agri).

### Prerequisites

#### Tools

* PlatformIO or Arduino IDE, see [Getting Started](https://github.com/mitra42/frugal-iot/wiki/Getting-Started).
* Multimeter - to check battery polarity and voltages.
* Small screwdriver for the screw terminals.
* Saw or sharp knife, to cut the pipe and notch the end caps.
* SuperMini only: soldering iron, and the tools in [Building a battery pack](https://github.com/mitra42/frugal-iot/wiki/Building-a-battery-pack#prerequisites-tools).

#### Components

| Item | SuperMini | Sensor board | Notes |
|---|---|---|---|
| SHT30 or SHT40 in 1 m tube | [€2.53](https://www.aliexpress.com/item/1005009355182576.html) | same | Air temperature and humidity, I2C. |
| DS18B20 on 1 m cord | [€0.73](https://www.aliexpress.com/item/1005008024174225.html) | same | Soil temperature, OneWire. |
| Capacitive soil moisture probe | [€0.74](https://www.aliexpress.com/item/1005007353966390.html) | same | With its 3-wire lead. |
| Board | [C3 SuperMini €1.47](https://www.aliexpress.com/item/1005007729799179.html) | [sensor board V0.4](https://github.com/mitra42/frugal-iot-hw-sensor) | |
| Screw terminals | 2.54 mm pitch PCB blocks, 8 ways per side | fitted | |
| Pull-up resistor | 4.7kΩ | fitted | For the DS18B20. |
| Power | [battery pack](https://github.com/mitra42/frugal-iot/wiki/Building-a-battery-pack#components), about €5-8 with panel | LiPo cell (any leads, it goes on a screw terminal), and a 5V or USB solar panel | |
| 40mm pipe and end caps | ~€0.50 | same | Offcuts, and caps from a plumbing supplier. |

Prices are approximate, shop around.

### Sensors

* **SHT30 / SHT40:** the difference doesn't matter here, so buy on price. Get the version in a tube - it is hard to make a housing that is weatherproof and still lets humidity in.
* **DS18B20:** get the sealed version on a cord; it goes straight into the soil.
* **Soil moisture:** capacitive, as resistive probes corrode. They work in reasonably consistent soil, not in compost.
* Check the wire colours on the SHT and DS18B20 cables - they are not standard.
* A light sensor is easy to add on I2C.

### Building it - SuperMini

#### Screw terminals

Solder 2.54 mm screw terminal blocks into both rows of pins, so every connection is a screw terminal. That, and the DS18B20 pull-up, is the only soldering on the board.

* Two wires share the `G` terminal: the battery pack's GND and the DS18B20's GND.
![[Pasted image 20261207193529.png]]
#### Power

This version needs the [battery pack](https://github.com/mitra42/frugal-iot/wiki/Building-a-battery-pack) - build and size it following that page. It connects on three terminals.

| Battery pack | SuperMini |
|---|---|
| Booster 5V out | 5V |
| Booster GND out | G |
| Battery sense (between the two 100k resistors) | 4 |

Check the booster output is 5V with the multimeter before connecting it.

#### Sensors

| Sensor | Wire | SuperMini |
|---|---|---|
| SHT | GND | 7 |
| | VCC | 10 |
| | SDA | 20 |
| | SCL | 21 |
| DS18B20 | VCC | 5 |
| | DATA | 6 |
| | GND | G |
| Soil probe | GND | 3 |
| | VCC | 1 |
| | AOUT | 0 |

![Wiring the sensors and battery pack to an ESP32-C3 SuperMini](wiring_agri_supermini.png)

* The DS18B20 needs a 4.7kΩ resistor between VCC and DATA. Add it inline in the lead, the red line is VCC, yellow is DATA:

  ![DS18B20 pullup resistor](https://github.com/user-attachments/assets/79e14680-129d-4a21-a5ec-6a50a68cdf9d)

* The sensors are powered from pins, so they are off between readings.
* The GPIO numbers are printed on the back of the SuperMini.
* Don't use 2, 8 or 9 - see [Pin usage](https://github.com/mitra42/frugal-iot/wiki/Pin-usage-on-various-dev-boards#tenstar-esp32-c3-supermini).

These match `[env:supermini]` in `examples/agri/platformio.ini`.

### Building it - sensor board V0.4

The sensors go on J2 / J12, the cell on J4 and the panel on J6. No battery pack is needed.

| Sensor | Wire | Sensor board |
|---|---|---|
| SHT | GND | J2 pin 1 - GND |
| | SDA | J2 pin 2 - SDA (GPIO6) |
| | SCL | J2 pin 3 - SCL (GPIO7) |
| | VCC | J2 pin 4 - 3V3_SW |
| DS18B20 | GND | J2 pin 5 - GND |
| | DATA | J2 pin 6 - SENS1 (GPIO0) |
| | VCC | J2 pin 7 - 3V3_SW |
| Soil probe | GND | J12 pin 8 - GND |
| | AOUT | J12 pin 9 - SENS2 (GPIO1) |
| | VCC | J12 pin 10 - 3V3_SW |

![Wiring the sensors, cell and solar panel to the Frugal-IoT sensor board](wiring_agri_fiot04.png)

* The DS18B20 pull-up and the I2C pull-ups are on the board.
* `3V3_SW` is switched off in deep sleep, so the sensors only use power when the board is awake.
* The cell goes on the J4 screw terminal: "+" is the square pad, on the right. Check the cell's leads with the multimeter, their colours are not always right.
* Use a 5V panel of up to about 1W on J6 (a 5.6V zener on the board clamps it), or a USB solar panel in the USB-C. Never use both at once. See [Using with solar](https://github.com/mitra42/frugal-iot/wiki/Using-Frugal-IoT-Hardware#using-with-solar).
* Size the cell and panel with [Using Frugal IoT Hardware - Sizing](https://github.com/mitra42/frugal-iot/wiki/Using-Frugal-IoT-Hardware#sizing).

These match `[env:fiot02]` in `examples/agri/platformio.ini`, which is also the environment for V0.4.

### Enclosure

<img width="320" align="right" alt="Agriculture sensor prototype" src="https://github.com/user-attachments/assets/ee92183c-e9eb-4e4d-8413-9e9387828c95" />

* Plumbing pipe with end caps is the cheapest enclosure: easy to get locally, and no shipping.
* The board, and the battery, go in the pipe; foam stops them rattling.
* Bring the sensor and panel cables out through notches in the caps, see [Construction tips and tricks](https://github.com/mitra42/frugal-iot/wiki/Construction-tips-and-tricks).
* Tape loose end caps.

### Programming

Follow [Getting Started](https://github.com/mitra42/frugal-iot/wiki/Getting-Started), with [`examples/agri`](https://github.com/mitra42/frugal-iot/tree/main/examples/agri).

* PlatformIO environment: `supermini` or `fiot02`.
* Arduino IDE: see the table in the [example's README](https://github.com/mitra42/frugal-iot/tree/main/examples/agri) for the board and any define needed.
* With a battery it deep sleeps between readings; the battery voltage is also sent, see [Battery monitoring](https://github.com/mitra42/frugal-iot/wiki/Building-a-battery-pack#programming---battery-monitoring).

### Troubleshooting

* **A sensor reads nothing:** check its wires against the tables, then compile with `-D SENSOR_SHT_DEBUG`, `-D SENSOR_DS18B20_DEBUG` or `-D SENSOR_SOIL_DEBUG`.
* **SuperMini won't connect to WiFi:** counter-intuitive, but try lower power, `-D SYSTEM_WIFI_TX_POWER=WIFI_POWER_8_5dBm`.
* **Node stops overnight:** battery or panel too small - see [Building a battery pack - Troubleshooting](https://github.com/mitra42/frugal-iot/wiki/Building-a-battery-pack#troubleshooting).

### Ways to adapt and expand

* **Irrigation:** pair it with a Sonoff to control mains powered irrigation or a fan. 12V irrigation needs a relay board (TODO write up).
* **Google Sheets:** data can also go to a Google Sheet; this needs a step by Mitra until it is in admin - ask if you want it (TODO write up).
* **LoRa:** for more dispersed sites, it could be built on a LoRa board - ask Mitra.
