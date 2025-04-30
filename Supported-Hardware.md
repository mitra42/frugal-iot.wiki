
## List of Development Boards; Sensors and Actuators tested

### Development boards 

  | EURO | Processor | I2C socket | Antenna socket | Color LED | Battery |  
-- | -- | -- | -- | -- | -- | -- | --
D1 Mini V4 | [€1.76](https://www.aliexpress.com/item/1005004541279992.html) | ESP8266 | N | N | N | N | Also tested older V0 and V3.1.0
C3 Pico | [€5.30](https://www.aliexpress.com/item/1005004866531117.html) | ESP32 | Y | N | Y | Y |  
D1 pro V3 | [€3.64](https://www.aliexpress.com/item/1005006291119196.html) | ESP8266 | N | Y | N | N | (blue) Add antenna for €0.53
D1 pro V2 | [€6.63](https://www.aliexpress.com/item/32724692514.html) | ESP8266 | Y | Y | N | Y | (green) Add antenna for €0.53
WVroom | ? | ESP32 |   |   |  |  | Tested on their board at Kopernik - no details
S2 Mini V1| [€2.45](https://www.aliexpress.com/item/1005006291119196.html) | ESP32 S2| N | N | N | N | Lots of GPIO (including A2D and D2A)

### Sensors 


Measures  | Device  | Const | Interface
-- | -- | -- | --
Temperature & Humidity | SHT30 | €0.94 | I2C
Temperature & Humidity | DHT11 | €1.46 | OneWire
Temperature & Humidity | DHT22 | €1.55 | OneWire
Soil moisture (capacative) |   | €0.74 | Analog
Light | BH1750 |   | I2C
Battery |   |   | Analog
Buttons | switches |   | Digital debounced
Load Cell | HX711 | [€1.80](https://www.aliexpress.com/item/1005007818014643.html) | Custom

Next up: Not necessarily in this order:

Some packaged SHT30’s for easier use; **Air Quality**: [SGP30](https://www.aliexpress.com/item/1005004410104058.html?); [ENS160+AHT21](https://www.aliexpress.com/item/1005007487109675.html);  **UV** [GUVA-S125D 3528](https://www.aliexpress.com/item/1005006339839716.html); **Pressure(( [MS5803](https://www.aliexpress.com/item/1005002282142016.html); *GPS* [ATGM336H](https://www.aliexpress.com/item/1005004862529455.html); *Soil Resistive*; *Salinity*; *Temperature/Humidity/Pressure* [AHT20+BHP280](https://www.aliexpress.com/item/1005007702473893.html) ; [BMP180](https://www.aliexpress.com/item/1005006223885039.html)

### Actuators

   | Cost |  
-- | -- | --
Relay shield | 2.67 |
Monochrome LED | built in |

Next Up (not necessarily this order); RGB LEDs

### Reprogrammed complete devices 

   | Cost |  
-- | -- | --
Sonoff | [€4](https://www.aliexpress.com/w/wholesale-sonoff-basic-r2.html) | Simple mains relay, easily wired into lights, fans etc [Programming details](https://github.com/mitra42/frugal-iot/wiki/Programming-a-Sonoff)|
LilyGo Higrow | [€10 (€16 with case)](https://www.aliexpress.com/item/32815782900.html) | Plant control - including BH1750; DHT11; Switches; Capacitive Soil; Motor/pump Control |


