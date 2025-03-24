# Frugal IoT - Nodes

Sensor nodes, typically consist of some combination of
* An off the shelf development board (aka dev-board) which includes communications (WiFi, LoRaWan, or GSM)
* One or more sensors for example for temperature & humidity, or light
* One or more actuators - such as a relay or a light
* A way to power them 
* An enclosure (box) of some sort. 

For example this simple node, consists of:
* a D1 Mini Pro dev board with an ESP8266 processor and WiFi (~€2.80)
* An SHT30 temperature and humidity sensor (€2-3)
* A cable that plugs into a USB power supply
* In a cheap ABS box €0.35

So overall cost about €6

![7A74BC3B-C3BF-4955-83CE-E6EDC4C1730E_1_105_c](https://github.com/user-attachments/assets/92bc7dd0-e85b-4184-8957-c24cfc3ab3d5)

## Hardware conversions

Some off the shelf consumer hardware is easily re-programmable, and so the devices can easily be included in the Frugal IoT system, and appear on dashboards etc.  A couple of examples are:
#### Sonoff 

The Sonoff is a simple relay for mains power, and is easily [reprogrammed](https://github.com/mitra42/frugal-iot/wiki/Programming-a-Sonoff) .

#### Lilygo Higrow

A combination temperature / humidity / light / soil sensor with a couple of buttons, and a motor control. We can program it, and replace most of the functionality. More details to come. 

## List of Development Boards; Sensors and Actuators tested

### Development boards 

#### Which dev boards and sensors have been tested ? 

The list of sensors and dev-boards tested is expanded frequently - coming soon to the Wiki, but in brief 
Dev boards: ESP32:  Lolin C3 Pico; Wvroom; 
Dev boards: ESP8266: Lolin D1 mini; mini pro v3; mini pro v4; 
Sensors: Temperature & Humidity (DHT11, DHT22, or SHT30); Capacative Soil Sensors; General Analog reading; Battery level; 
Actuators: LED; Relay; General digital output


