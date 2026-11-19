# Tools and parts

What I'd recommend having to work on a fairly wide range of hardware. Prices are where I bought them, usually AliExpress - none of these need a particular brand.

### Tools and related consumables

Item | Cost | Notes  
-- | -- | --
Soldering Iron |~€10 | Any one with fine bits (I would not recommend the one I purchased as bits were not available). 
Soldering magnifier and clips | [€7.00](https://www.aliexpress.com/item/1005005300812323.html) | You really need an extra pair of hands
Solder Mat | [€2.04](https://www.aliexpress.com/item/1005005241808257.html) | Solder splashes damage desks
Sharp knife | [€1.39](https://www.aliexpress.com/item/1005003944931948.html) | I find a small really sharp knife, like that shown is important for clearing solder mistakes etc
Diagonal Pliers | [€2.97](https://www.aliexpress.com/item/1005008516076700.html) | Pretty much anything will do, mostly for cutting and stripping wires, sine most wire strippers don't do small wires well.
Drill and bit || If you want to add external aerials to boxes 
Multimeter | [€3.80](https://www.aliexpress.com/item/1005006866112136.html) | Doesnt have to be fancy, I prefer the non-auto-ranging type.
USBC power measurement | [€5.65](https://www.aliexpress.com/item/1005007054185922.html) | if you want to test power requirements or work on power, I have the KWS-2302C
Philips screwdriver | | 
Heat shrink + heat gun | [€7.84](https://www.aliexpress.com/item/1005007094068304.html) | heat shrink is used to insulate solder joints, you can use a hair dryer if necessary but it tends to heat, and risk damaging, everything around it.  
Solder sucker | [€2.35](https://www.aliexpress.com/item/1005006000431903.html) | Because we all make mistakes
Cable/zip ties | [€1.16](https://www.aliexpress.com/item/4000811286458.html) | to hold things together, and relieve strain - get the smallest ones.  
Velcro cable ties | [US7.65](https://www.amazon.com.au/VELCRO-Brand-Reusable-Fastening-Organizing/dp/B001E1Y5O6) | You can certainly get cheaper, but I keep coming back to these ones. 
FTDI programmer | [€1.28](https://www.aliexpress.com/item/1005007395673301.html) | For programming sonoffs
USB power supply | |
USB cables | | Make sure they will do data as well as power - USB-C and USB-A to whatever your laptop has
USBA-USBC adapter | [€0.92](https://www.aliexpress.com/item/1005007054537597.html) | My laptop is USBC (Mac) so these are helpful
I2C cables | [€2.34](https://www.aliexpress.com/item/1005001649158434.html) | You want SH1.0 4P for the lolin or Lilygo boards
Total      | ~€54.60 | 

### Parts for sensors
#### Development boards: 

See  [supported hardware](https://github.com/mitra42/frugal-iot/wiki/Supported-Hardware) where you will find a list of boards currently tested. There is a note at the bottom for recommended ones, and I would recommend getting a couple of each since there is nothing more annoying than frying a board, and not having a $5 replacement!  My current go-to's for development are [Super Mini Pro](https://www.aliexpress.com/item/1005009897797706.html) because its antenna gives decent wifi range and the [Songxin C3 + OLED](https://www.aliexpress.com/item/1005008079598101.html) because the small OLED helps debugging, but any ESP32 dev board should work fine.

Get three of the [Lilygo T3S3](https://www.aliexpress.com/item/1005004627139838.html) or [Heltec](https://www.aliexpress.com/item/1005008289472407.html) if you want to test LoRa mesh networking. 

#### Sensors
This will depend what you want to measure.  I generally develop and test on the [SHT30](https://www.aliexpress.com/item/1005009943087915.html). I often develop cheap ones but for deployment prefer this one, with about a 1 meter cable.

You will want at least one sensor that returns analog. I test on the [capacative soil moisture detector](https://www.aliexpress.com/item/1005007353966390.html). 

See  [supported hardware](https://github.com/mitra42/frugal-iot/wiki/Supported-Hardware) for other options.

#### Actuators

I would recommend getting a few of the [Sonoffs R4 Basic](https://www.aliexpress.com/item/1005006186414209.html). The R2 is too small for OTA, and the R3 is not easily programable. Note that the FTDI tool shown above is needed for programming.

See  [supported hardware](https://github.com/mitra42/frugal-iot/wiki/Supported-Hardware) for other options.

#### Enclosures

I have had good results with the range of ABS boxes from Vance. They come in different sizes, e.g. [61x36x22 for €0.30 plus shipping](https://www.aliexpress.com/item/1005008685113834.html) which is a good width for most development boards.  Because shipping costs more than the product on boxes, it might be worth looking locally, or buying a larger quantity. 

More recently I've taken to using 40mm pipe with [end-caps](https://www.aliexpress.com/item/1005009467392619.html) because its available anywhere.  

#### Power

I have built a variety of power solutions - see [Power Design](https://github.com/mitra42/frugal-iot/wiki/Power-design) for the breakdown. 

For development, a USB cord to your laptop works fine. Do not assume nodes will work with power-banks, the banks turn off at the low current that a node draws, so rarely work. 

