# Pins usage on various boards

## D1 Mini compatable
Several of the boards we use are compatible with the D1 mini shields. These include

* Lolin D1 Mini itself - ESP8266 
* Lolin C3 Pico - ESP32
* Lolin S2 (?) - ESP8266

This doc is to help align the thinking around sensor shields to avoid pin clashes making it harder to use 
various combinations.

At the moment this is less of a concern as we aren't using shields, but on the smaller (ESP8266) devices, 
it is still worth avoiding pin clashes. 

Starting with the top left of the board as looking down on the shield, and running down that side,
and then down the right hand side.

| D1 | C3| used by|
|----|---|--------|
|RST |EN | |
|    |   | *Left side*|
|A0  |3  | Only analog on D1, so should be used by soil sensor|
|    |   | Vbat when pads shorted |
|D0,16|2  | Analog reads 4095 on C3 |
|D5,14|1  | Works on C3 for analog; SPI CLK |
|D6,12|0  | Works on C3 for analog; SPI MISO |
|D7,13|4  | Works on C3 for analog currently using for Soil but not fixed; SPI MOSI|
|D8,15|5  | Gets error message if used as analog on C3; on D1 mini boot fails if pulled high; SPI CS|
|3V3 |3V3| DHT/SHT shield |
|    |   | *Right side*|
|TX,1|TX | |
|RX,3|RX | |
|D1,5|10 | Analog always reads 0 on C3 - used by Relay shield - used by SHTshield for I2C-SCL |
|D2,4|8  | Analog always reads 0 on C3  used by SHT shield for I2C-SDA |
|D3,0|7  | Analog reads 0 and seems connected to LED |
|    |   | C3-pico connected (via solder pad) to LED|
|D4,2,GPIO0|6  | Used for DHT library must be high at boot (pulled high by DHT card);SD shield default  |
|GND |  |GND| |
|5V  |  |5V |Soil Sensor|

Open questions
* which pins are C3 and D1 using for LED
* Any mapping between other designations e.g. GPIOX and the physical pins
* Which pins are SHT shields using for I2C
