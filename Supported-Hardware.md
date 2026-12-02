
## List of Development Boards; Sensors and Actuators tested

Note that for most parts, we have listed a supplier - usually the one for the unit tested, and restricted to AliExpress "Choice" so it includes shipping. Prices fluctuate, so a search on aliexpress or elsewhere may turn up cheaper parts - especially if buying in quantity. 

### Development boards 

  | EURO | Processor | Flash/SRam/PSRam | I2C socket | Antenna socket | Color LED | Battery | LoRa | OLED |  
-- | -- | -- | -- | -- | -- | -- | -- | -- | -- | --
D1 Mini V4 | [€1.76](https://www.aliexpress.com/item/1005004541279992.html) | ESP8266 | 4M/160K | N | N | N | N | N | N |
C3 Pico | [€5.30](https://www.aliexpress.com/item/1005004866531117.html) | ESP32C3 | 4M/400K | Y | N | Y | Y | N | N |  
C3 Supermini | [€1.47](https://www.aliexpress.com/item/1005007729799179.html) | ESP32C3 | 4M/400K | N | N | Y | N | N | N |
SX C3 OLED | [€3.34](https://www.aliexpress.com/item/1005008079598101.html) | ESP32C3 | 4M/400K | N | N | ? | N | N | 0.42" |
D1 pro V3 | [€3.64](https://www.aliexpress.com/item/1005006291119196.html) | ESP8266 | 16M/160K | N | Y | N | N | N | N | (blue) Add antenna for €0.53
D1 pro V2 | [€6.63](https://www.aliexpress.com/item/32724692514.html) | ESP8266 | 16M/160K | Y | Y | N | Y | N | N | (green) Add antenna for €0.53
Node MCU Wroom32 | [€3.57](https://www.aliexpress.com/item/1005007050459447.html) [Rs343](https://robocraze.com/products/nodemcu-32-wifi-bluetooth-esp32-development-board30-pin?variant=42268194046176) | ESP32 | 4M/520K | N | N | N | N | N | N | Tested by GDT
S2 Mini V1| [€2.45](https://www.aliexpress.com/item/1005006291119196.html) | ESP32 S2| 4M/320K/2M | N | N | N | N | N | N | Lots of GPIO (including A2D and D2A)
Lilygo T3 S3| [€20.04](https://www.aliexpress.com/item/1005004627139838.html) | ESP32 S3| 4M/512K/2M | Y | Y | N | Y | Y | 0.96" 128x64 | 
Lilygo TTGO| [€19.17](https://www.aliexpress.com/item/32872078587.html) | ESP32 (S3?)| 4M/520k/? | Y | Y | N | Y | Y | 0.96" 128x64 | 
Lilygo Tbeam| [??](???) | ESP32 S3 | ? | Y | Y | N | Y | Y | 1.3" | Oled depends on model; has GPS - unsure which model tested
Heltec WiFi LoRa V3| [€21.88](https://www.aliexpress.com/item/100500828947240.html) | ESP32 S3| 8M/512K++? | N | Y | N | Y | Y | 0.96" 128x64 | Has a really nice case
Heltec WiFi LoRa V4| [€31.94](https://www.aliexpress.com/item/1005010348038583.html) | ESP32 S3| 16M/2M | N | Y | ? | Y+Solar | Y | 0.96" 128x64 | Optional GPS

Which to choose ....

* For absolute budget, I would until recently have suggested D1 Mini V4, but C3 boards like the Supermini are edging them out. 
* If WiFi range is the concern then the D1 Mini Pro V3 clone
* If you need lots of ports then the S2 Mini V1
* If you want a tiny display - either remote, or on the sensor, the SX C3 with its 0.42" OLED is hard to beat. 
* If you want the plug and play of a I2C port (for developing) and/or built in charger, I prefer the C3 Pico.
* If your devices need to be out of range of WiFi and mesh to a gateway (via LoRa) choose the LilyGo T3S3 or Heltec, they are similar and the Heltec has the advantage of a nice 3D-printed case which may work well. 

For pricing - generally check the official stores, especially to check for current models etc, then compare prices and model numbers on resellers. [Lilygo](https://www.aliexpress.com/store/2090076); [Lolin/Wemos](https://www.aliexpress.com/store/1331105); [Heltec](https://www.aliexpress.com/store/1102192678)

See the [Pin usage guide](https://github.com/mitra42/frugal-iot/wiki/Pin-usage-on-various-dev-boards) for more info on specific boards.

### Sensors 


Measures  | Device  | Const | Interface | Notes
-- | -- | -- | -- | --
Temperature & Humidity | SHT30 | see below | I2C
Temperature & Humidity | SHT40 | see below | I2C
Temperature & Humidity | DHT11 | €1.46 | OneWire
Temperature & Humidity | DHT22 | €1.55 | OneWire
Temperature | DS18B20 | €0.74 | OneWire
Air Quality (TVOC, eCO2, AQI, Temp, Humidity) | ENS160+AHT21 | [€3.04](https://www.aliexpress.com/item/1005007487109675.html) | I2C
Soil moisture (capacative) |   | [€0.74](https://www.aliexpress.com/item/1005007353966390.html) | Analog
Soil moisture & temperature | RS485 probe (DFRobot SEN0600 and similar) |   | Modbus/RS485 | See [RS485 soil probes](#rs485-soil-probes) - check the register order
Light | BH1750 | [€1.28](https://www.aliexpress.com/item/1005004968867062.html) | I2C
Battery |   |   | Analog
Buttons | switches |   | Digital debounced
Load Cell | HX711 2kg | [€1.69](https://www.aliexpress.com/item/1005007818014643.html) | Custom | Single load sensor
Load Cell | HX711 200kg | [€4.29](https://www.aliexpress.com/item/1005006593556468.html) | Custom | Get the version with the brackets
GPS | Quectel L76K GPS | ... | Custom | Optional with Heltec WiFi LoRa V4

#### SHT - Temperature, Humidity, Pressure Sensors

So far I've tested and like - for different reasons - the Protected SHT30 or SHT40; the DS18B20 (for soil temperature); and AHT20+BMP280 if you need pressure, BME280 is waiting testing but should replace AHT20+BMP280.  

| Sensor | THP | Purchase | Connection | I2C Addr | Protected | Notes |
|--------|-----|----------|------------|----------|-----------|-------|
| [Lolin SHT30 shield](https://www.wemos.cc/en/latest/d1_mini_shield/sht30.html) | TH | [€3.38](https://www.aliexpress.com/item/32762136940.html) | Shield or Socket | 0x45 | No | Standard shield, good for developing |
| SZHJW SHT30 | TH | [SHT30-D for €0.90](https://www.aliexpress.com/item/1005005142437608.html) | holes | 0x44 | No | Cheapest I have found |
| Protected SHT30 | TH | [~€0.83 at 10x](https://www.aliexpress.com/item/1005004105448773.html) | 1 metre cable | 0x44 | Yes | Really nice for remote probe or through wall - multiple suppliers, shop around |
| Protected SHT40 | TH | [€1.56](https://www.aliexpress.com/item/1005009249847895.html) | 1 metre cable | 0x44 | Yes |  |
| Waterproof DS18B20 | T | [€0.74 at 10x](https://www.aliexpress.com/item/1005008024174225.html) | 1 meter cable | OneWire | Yes | Only does temperature, but waterproof |
| AHT20 or AHT21 | TH | | board | I2C | No | Often on a [board with BMP280](https://www.aliexpress.com/item/1005007702473893.html) |
| BMP280 | T P | | board | I2C | No | Often on a [board with AHT20](https://www.aliexpress.com/item/1005007702473893.html) |
| BME280 | THP | | board | I2C | No | Better replacement for AHT20+BMP280 board (untested) |
| BME680 | THP+gas | | board | I2C | No | Updated BME280 with gas test |

#### RS485 soil probes

Enable with `-D SENSOR_SOILMODBUS_WANT`, and add one `Sensor_SoilModbus` per probe in the sketch (see `examples/all`). A fresh probe answers at slave id 1.

**You have to say which value comes first.** The probe returns two numbers, moisture and temperature, but probes do not agree on the order, and the cheap unlabelled ones cannot be asked which kind they are. So each `Sensor_SoilModbus` takes `Sensor_SoilModbus::MOISTURE_FIRST` or `Sensor_SoilModbus::TEMP_FIRST` after the slave id, and a sketch that leaves it out will not compile:

```cpp
System_RS485* rs485 = new System_RS485(&Serial1);
frugal_iot.sensors->add(new Sensor_SoilModbus("soilmodbus", "Soil probe", 1, Sensor_SoilModbus::TEMP_FIRST, rs485, true));
```

The first cheap probe we tested puts temperature first. If you chose wrong, you will see:

* In air, the moisture reads about the same as the air temperature, and the temperature reads a few degrees.
* In water, you get `reading failed validation` in the debug output, because 100% moisture is being read as 100°C.

To check, turn on `-D SENSOR_SOILMODBUS_DEBUG` and put the probe in water. The raw value that jumps towards 1000 (100%) is the moisture.

**Several probes on one bus** each need a different slave id. Probes all ship as slave id 1, so give each sensor an id from 2 up and let Frugal-IoT renumber them: build with `-D SENSOR_SOILMODBUS_AUTOPROVISION` and plug the probes in one at a time, in the order the sensors are added in the sketch - or plug in one probe and press "Assign to new probe" on that sensor in the node's web page. It works on both kinds we have seen (OSPIT's keep their id at register 0x07D0, the cheap one at 0x0030; Frugal-IoT checks which). If the debug output says the probe is `not answering there yet`, power-cycle it.

**Identifying an unknown probe**: `rs485->scan(1);` after `frugal_iot.setup()` prints everything the probe at slave id 1 will say about itself. For a probe that already has its own id, keep a pointer to its sensor and call `soil->scan();`. Take it out again afterwards; it holds up the start for about 25 seconds.

**Probe not answering at all?** Some probes ship at 4800 baud, and Frugal-IoT talks at 9600 (`SYSTEM_RS485_BAUD`). With `-D SENSOR_SOILMODBUS_AUTOPROVISION` (or the "Assign to new probe" button) Frugal-IoT looks for a new probe at 4800 too and switches it to 9600 itself, for the two kinds we know the settings of. Otherwise, build with `-D SYSTEM_RS485_BAUD=4800`. If you are following someone's `mbpoll` notes, mbpoll counts registers from 1, so its `-r 0x7D1` is register 0x07D0.

For more detail on the bus, also turn on `-D SYSTEM_MODBUS_DEBUG`. After a failed read the node waits 10 cycles before asking that probe again; the debug output says `not asked, retrying in N cycles` while it waits, and `no reply` only when it really asked.

#### Next up: Not necessarily in this order:

**Air Quality**: [SGP30](https://www.aliexpress.com/item/1005004410104058.html?);
**UV** [GUVA-S125D 3528](https://www.aliexpress.com/item/1005006339839716.html);
**Pressure(( [MS5803](https://www.aliexpress.com/item/1005002282142016.html);
*Soil Resistive*; 
*Salinity*; 
[BMP180](https://www.aliexpress.com/item/1005006223885039.html)

### Actuators

   | Cost |  |
-- | -- | -- |
Relay shield | 2.67 | |
Monochrome LED | built in | |
OLED display | builtin | on Heltecs and Lilygo LoRa's, and the tiny 0.42" ones |
LCD-I2C display | [€1.47](https://www.aliexpress.com/item/1005006100081942.html) | Shop around, quality varies |

Next Up (not necessarily this order); RGB LEDs

### Reprogrammed complete devices 

   | Cost |  
-- | -- | --
Sonoff Basic R2| [€4](https://www.aliexpress.com/w/wholesale-sonoff-basic-r2.html) | Simple mains relay, easily wired into lights, fans etc [Programming details](https://github.com/mitra42/frugal-iot/wiki/Programming-a-Sonoff) [Issue 108](https://github.com/mitra42/frugal-iot/issues/108)|
| Sonoff Basic R4 | [€5.66](https://www.aliexpress.com/item/1005006235161737.html) |The ESP32 version of the Sonoff |
LilyGo Higrow | [€10 (€16 with case)](https://www.aliexpress.com/item/32815782900.html) | Plant control - including BH1750; DHT11; Switches; Capacitive Soil; Motor/pump Control |


