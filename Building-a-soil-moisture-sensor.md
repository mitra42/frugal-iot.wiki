# Building a soil moisture sensor
<img width="200" align="right" alt="Soil moisture probe in the end of a pipe" src="soilsensor_in_pipe.jpeg" />

This page describes how to build a solar powered soil moisture sensor, using a cheap capacitive probe. The probe pokes out of the end of a length of pipe, which holds the dev board and battery.

There are two versions:

* **SuperMini** - an ESP32-C3 SuperMini dev board, powered by the Frugal-IoT [battery pack](https://github.com/mitra42/frugal-iot/wiki/Building-a-battery-pack). Cheapest, but needs soldering.
* **Sensor board** - the [Frugal-IoT sensor board V0.2](https://github.com/mitra42/frugal-iot/wiki/Using-Frugal-IoT-Hardware), which has the charger built in and screw terminals, so needs no soldering.

The code is [`examples/soil`](https://github.com/mitra42/frugal-iot/tree/main/examples/soil).

### Prerequisites

#### Tools

* PlatformIO or Arduino IDE, see [Getting Started](https://github.com/mitra42/frugal-iot/wiki/Getting-Started).
* Multimeter - to check battery polarity and voltages.
* A cup of water, for calibrating.
* Saw or sharp knife, to cut the pipe and the slot in the end cap.
* SuperMini only: soldering iron, and the tools in [Building a battery pack](https://github.com/mitra42/frugal-iot/wiki/Building-a-battery-pack#prerequisites-tools).
* Sensor board only: small screwdriver for the screw terminals.

#### Components

| Item | SuperMini | Sensor board | Notes |
|---|---|---|---|
| Capacitive soil moisture probe | [€0.74](https://www.aliexpress.com/item/1005007353966390.html) | same | With its 3-wire lead. |
| Dev board | [C3 SuperMini €1.47](https://www.aliexpress.com/item/1005007729799179.html) | [sensor board V0.2](https://github.com/mitra42/frugal-iot-hw-sensor) | |
| Power | [battery pack](https://github.com/mitra42/frugal-iot/wiki/Building-a-battery-pack#components), about €5-8 with panel | LiPo cell with JST-PH plug, and a 5V or USB solar panel | See sizing below. |
| 40mm pipe and end caps | ~€0.50 | same | Offcuts, and caps from a plumbing supplier. |

Prices are approximate, shop around.

### Size the battery and panel

Work out the battery and panel before buying them. The method is in [Building a battery pack - Size it first](https://github.com/mitra42/frugal-iot/wiki/Building-a-battery-pack#size-it-first); these are the numbers for this sensor, as `examples/soil` is set up.

* On battery the node wakes every 10 minutes for 30 seconds, and deep sleeps in between.
* The probe is only powered while the node is awake.
* Measure your own node with a USB power meter, and redo the numbers with what you measure.

#### SuperMini and battery pack

Estimated at 150mA awake and 1mA asleep, which is about 8.5mA average at 5V, or about 1Wh a day.

| | 3 days without sun |
|---|---|
| Battery | 4.2Wh, about 1150mAh at 3.7V - an 18650, or a 2000mAh RC cell |
| Panel, 4 sun hours | 0.5Wp |
| Panel, 2 sun hours | 1.0Wp |
| Panel, 1 sun hour | 2.0Wp |

#### Sensor board

The board is more efficient: measured at 4.7mA average when awake about 5% of the time, so about 114mAh a day. Its charger and regulator are linear, so work in mAh, see [Using Frugal IoT Hardware - Sizing](https://github.com/mitra42/frugal-iot/wiki/Using-Frugal-IoT-Hardware#sizing).

* An 80mA panel gives about 320mAh in 4 sun hours, about 2.8 times what it uses.
* A 350mAh cell gets it through about 3 days without sun.
* Check the cell is big enough for the charge current, see [Cell size and C-rate](https://github.com/mitra42/frugal-iot/wiki/Using-Frugal-IoT-Hardware#cell-size-and-c-rate).

### Building it - SuperMini

#### Battery pack

Build the pack following [Building a battery pack](https://github.com/mitra42/frugal-iot/wiki/Building-a-battery-pack). It connects to the SuperMini on three pins.

| Battery pack | SuperMini |
|---|---|
| Booster 5V out | 5V |
| Booster GND out | G |
| Battery sense (between the two 100k resistors) | 4 |

Check the booster output is 5V with the multimeter before connecting it.

#### Probe

| Probe | SuperMini | |
|---|---|---|
| GND | G | shared with the pack's ground |
| VCC | 5 | powers the probe only while it reads |
| AOUT | 3 | |

![Wiring a soil probe and battery pack to an ESP32-C3 SuperMini](wiring_soil_supermini.png)

* The GPIO numbers are printed on the back of the SuperMini.
* Check the labels on your probe - the order of its pins varies by brand.
* Pin 5 is on the other side of the board from the rest.
* Don't use 2, 8 or 9 - see [Pin usage](https://github.com/mitra42/frugal-iot/wiki/Pin-usage-on-various-dev-boards#tenstar-esp32-c3-supermini).

These match `[env:supermini]` in `examples/soil/platformio.ini`.

### Building it - sensor board v0.2

The probe goes on J12 (pins 8-10), the cell on J4 and the panel on J6.

| Probe | Sensor board |
|---|---|
| GND | J12 pin 8 - GND |
| AOUT | J12 pin 9 - SENS2 (GPIO1) |
| VCC | J12 pin 10 - 3V3_SW |

![Wiring a soil probe, cell and solar panel to the Frugal-IoT sensor board](wiring_soil_fiot02.png)

* `3V3_SW` is switched off in deep sleep, so the probe only uses power when the board is awake.
* Check the cell's polarity against the "+" and "-" on the board; JST-PH cells are not wired consistently.
* Keep the panel's open-circuit voltage at or below 6V, or use a USB solar panel in the USB-C. Never use both at once. See [Using with solar](https://github.com/mitra42/frugal-iot/wiki/Using-Frugal-IoT-Hardware#using-with-solar).

These match `[env:fiot02]` in `examples/soil/platformio.ini`.

### Putting it in the pipe

* Cut a slot in one end cap that the probe just fits through.
* Push the probe through from the inside, up to where its electronics start, so only the blade is outside.
* Seal round the slot, so water can't run down the probe into the pipe.
* The board, and the battery, go in the pipe; foam stops them rattling.
* Bring the panel cable out through a notch in the other cap, see [Construction tips and tricks](https://github.com/mitra42/frugal-iot/wiki/Construction-tips-and-tricks).
* In use, push the pipe in until the soil is at the line on the probe - not over the electronics.

### Programming

Follow [Getting Started](https://github.com/mitra42/frugal-iot/wiki/Getting-Started), with [`examples/soil`](https://github.com/mitra42/frugal-iot/tree/main/examples/soil).

* PlatformIO environment: `supermini` or `fiot02`.
* The node's WiFi network, and its name on the dashboard, is `Soil` followed by six characters.
* With a battery it deep sleeps between readings; the battery voltage is also sent, and below 3.4V it sleeps for an hour, see [Battery monitoring](https://github.com/mitra42/frugal-iot/wiki/Building-a-battery-pack#programming---battery-monitoring).

### Calibrating

The dry and wet readings in `platformio.ini` are only a starting point; every probe differs. Calibrate each probe once, before it goes in the ground. The node remembers it across resets and sleep.

1. Reset the node (button or power), and within three minutes join its WiFi network, `Soil` followed by six characters. The setup page opens, or browse to `http://192.168.4.1`.
2. With the probe dry and in air, press **Soil Moisture Tare**. That sets 0%.
3. Put the probe in water up to the line, type `100` in **Calibrate**, and submit. That sets 100%.

* The node stays awake while the setup page is in use.

### Troubleshooting

* **Reading stuck at 0 or 100%:** check the wiring against your probe's labels, and that AOUT is on 3 (SuperMini) or SENS2 (sensor board). Compile with `-D SENSOR_SOIL_DEBUG` to see the raw readings.
* **SuperMini won't connect to WiFi:** try lower power, `-D SYSTEM_WIFI_TX_POWER=WIFI_POWER_8_5dBm`.
* **Node stops overnight:** battery or panel too small - see the sizing above, and [Building a battery pack - Troubleshooting](https://github.com/mitra42/frugal-iot/wiki/Building-a-battery-pack#troubleshooting).

If you get stuck - please [open an issue on Github](https://www.github.com/mitra42/frugal-iot/issues/new). You will need an account, but it's free.
