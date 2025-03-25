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

  | EURO | Processor | I2C socket | Antennasocket | Battery |  
-- | -- | -- | -- | -- | -- | --
D1 Mini V4 | [€1.76](https://www.aliexpress.com/item/1005004541279992.html) | ESP8266 | N | N | N | Also tested older V0 and V3.1.0
C3 Pico | [€5.30](https://www.aliexpress.com/item/1005004866531117.html) | ESP32 | Y | N | Y |  
D1 pro V4 | [€3.64](https://www.aliexpress.com/item/1005006291119196.html) | ESP8266 | N | Y | N | (blue) Add antenna for €0.53
D1 pro V2 | [€6.63](https://www.aliexpress.com/item/32724692514.html) | ESP8266 | Y | Y | Y | (green) Add antenna for €0.53
WVroom | ? | ESP32 |   |   |   | Tested on their board at Kopernik - no details

### Sensors 

The list of sensors and dev-boards tested is expanded frequently - coming soon to the Wiki, but in brief 
Sensors: Temperature & Humidity (DHT11, DHT22, or SHT30); Capacative Soil Sensors; General Analog reading; Battery level; 
Actuators: LED; Relay; General digital output


