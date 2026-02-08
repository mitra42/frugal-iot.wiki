# NOTE THIS IS A WORK IN PROGRESS - JUST STARTED EDITING THIS AS OF 8 FEB 2026
# Building an Agriculture Sensor

This document gives you an idea for how you could build a simple agriculture sensor. 

The sensor measures soil temperature & moisture; and ambient temperature & humidity; it should be trivial to add a light sensor. 

This version is appropriate for running in a garden, or somewhere else close to infrastructure because it depends on WiFi, though it would also be possible to build using LoRa dev boards for more dispersed use cases (Mitra will help if you choose to try this). 

Power is presumed to come from a small solar panel, though a simpler version could be powered from a USB power source.

I have built two versions of this sensor, and will include photos of both, the sensor Graam Disha built as part of the Varta project is essentially the same.  The design is easy to adapt to different dev boards, enclosures etc.

## Construction of the sensor

The construction involves the following steps.

* Adding sensors to the board
* Adding a power solution
* Building into an enclosure

### Adding sensors

I use the following sensors in both designs. 

Prices include shipping (to Australia) and are at 10x quantity where this is cheaper; note that prices change frequently, and it is worth shopping around for similar products.

Sensing | Sensor | Connection | Housing | Cost | Notes
--------|--------|------------|---------|------|------
Temperature and Humidity | SHT30 or SHT40 in 1M tube | I2C | One metre cord+tube | [€2.53](https://www.aliexpress.com/item/1005009355182576.html) | Prices have almost doubled recently, shop around
Soil Temperature | DS18B20 | OneWire | One metre cord+tube | [€0.73](https://www.aliexpress.com/item/1005008024174225.html) | Waterproof so can be inserted in soil
Soil Moisture | Capacitive | Analog | 100mm blade | [€0.69](https://www.aliexpress.com/item/1005008024174225.html) | For reasonably consistent shallow soil





## Construction of power options

Largely pointer to power 

## Programming 

Copy/edit from SHT

### Configuration and installation

Pointers to elsewhere 

## Ways to adapt and expand this ....

### Controlling irrigation, etc
### Data to Google Sheets
