# NOTE THIS IS A WORK IN PROGRESS - JUST STARTED EDITING THIS AS OF 8 FEB 2026
# Building an Agriculture Sensor

This document gives you an idea for how you could build a simple agriculture sensor. 

The sensor measures soil temperature & moisture; and ambient temperature & humidity; it should be trivial to add a light sensor. 

This version is appropriate for running in a garden, or somewhere else close to infrastructure because it depends on WiFi, though it would also be possible to build using LoRa dev boards for more dispersed use cases (Mitra will help if you choose to try this). 

Power is presumed to come from a small solar panel, though a simpler version could be powered from a USB power source.

I have built two versions of this sensor, and will include photos of both, the sensor Graam Disha built as part of the Varta project is essentially the same.  The design is easy to adapt to different dev boards, enclosures etc.

## Construction of the sensor

The construction involves the following steps.

* Sensor selection
* Board selection
* Adding sensors to the board
* Adding a power solution
* Building into an enclosure

### Sensor selection

I use the following sensors in both designs. 

Prices include shipping (to Australia) and are at 10x quantity where this is cheaper; note that prices change frequently, and it is worth shopping around for similar products.

Sensing | Sensor | Connection | Housing | Cost |
--------|--------|------------|---------|------|
Temperature and Humidity | SHT30 or SHT40 in 1M tube | I2C | One metre cord+tube | [€2.53](https://www.aliexpress.com/item/1005009355182576.html)
Soil Temperature | DS18B20 | OneWire | One metre cord+tube | [€0.73](https://www.aliexpress.com/item/1005008024174225.html) |
Soil Moisture | Capacitive | Analog | 100mm blade | [€0.69](https://www.aliexpress.com/item/1005008024174225.html) | For reasonably consistent shallow soil

See below about possibly adding a light sensor

#### Temperature and Humidity

The differences between SHT40 and SHT30 are not significant in this application, so you can go on price. There are cheaper sensors, either bare, or in different housing, but I strongly recommend this version as its hard to come up with a housing that allows humidity testing, and is reasonably weather proof. 

Prices have almost doubled recently, shop around

#### Soil Temperature

You need a fully waterproog housing, as this will be inserted directly into the soil. These DS18B20 sensors are available from many suppliers, again - I recommend the sealed version on a cord. 

#### Soil Moisture

It is a little tricky to measure soil moisture, resistive sensors are available, but have a reputation of corroding rapidly.   I've used these capacitive sensors, but not yet for long enough to be sure of their longevity. 

They work much better in some soils/materials than others, for example trying to use them in a compost pile (or BSF pile) was a complete failure. 

### Selection of a development board

The sensors above require: an I2C port, or two digital pins; one digital pin for OneWire to the DS18B20; one analog pin for the soil moisture. In addition you'll need one analog pin for the battery sensor. 

Because it will be solar powered it needs to use Deep Sleep, this works much better on ESP32 (any version) than on ESP8266 (any version).

In addition, the requirement for two analog pins means you can't use the ESP8266. 

Power choice also determines board choice.  

An onboard battery works well, as power requirements are low since it will be in deep sleep most of the time. The only ESP32 board I know of (other than LoRa boards) is the C3 Pico for about [€5.50 each + €5](https://www.aliexpress.com/item/1005006753379252.html) so €6 at 10x.

Alternatively an external power bank - designed for IoT use, (not an off the shelf one for charging phones), will work. See [Power Design](https://github.com/mitra42/frugal-iot/wiki/Power-design). Note that the power-bank design may actually be less expensive since it makes it possible to use almost any dev board. The prototype below uses the Lolin S2 [€1.50-€2](https://www.aliexpress.com/item/1005006863750804.html).  You just need to check your chosen board exposes 4 GPIO pins (or 2 plus an I2C connector). 

### Construction of dev + sensors

Its fairly straightforward to build one of these. 

There are two complications which make the soldering tricky.
b: The DS18b20 needs an approximate 4.7kΩ resistor between 3.3V and data. Some have this already built in, but most do not. 
a: The are multiple connections to 3.3V (I2C + One Wire + Resistor + Soil ) and to Ground (I2C + One Wire + Soil).

https://www.aliexpress.com/item/1005006236993083.html

## Construction of power options

Largely pointer to power 

## Programming 

Copy/edit from SHT

### Configuration and installation

Pointers to elsewhere 

## Ways to adapt and expand this ....

### Controlling irrigation, etc
### Data to Google Sheets
