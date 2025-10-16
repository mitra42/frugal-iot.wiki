I have been asked what tools etc are in my kit, and what I would recommend for someone getting started in developing or building nodes.

Here is what I would personally recommend having.  I’ve provided sources and prices where I know them - I tend to buy on AliExpress, but none of the brands and tools are brand specific so you can buy wherever convenient (especially if the prices below are no longer current). 

## Tools and related consumables

Item | Cost | Notes  
-- | -- | --
Soldering Iron | | Any one with fine bits (I would not recommend the one I purchased as bits were not available). 
Soldering magnifier and clips | [€7.00](https://www.aliexpress.com/item/1005005300812323.html) | You really need an extra pair of hands
Solder Mat | [€2.04](https://www.aliexpress.com/item/1005005241808257.html) | Solder splashes damage desks
Sharp knife | [€1.39](https://www.aliexpress.com/item/1005003944931948.html) | I find a small really sharp knife, like that shown is important for clearing solder mistakes etc
Diagonal Pliers | [€2.97](https://www.aliexpress.com/item/1005008516076700.html) | Pretty much anything will do, mostly for cutting and stripping wires, sine most wire strippers don't do small wires well.
Drill and bit || If you want to add external aerials to boxes 
Multimeter | [€3.80](https://www.aliexpress.com/item/1005006866112136.html) | Doesnt have to be fancy, I prefer the non-auto-ranging type.
USBC power measurement | [€5.65](https://www.aliexpress.com/item/1005007054185922.html) | if you want to test power requirements or work on power, I have the KWS-2302C
Philips screwdriver | | 
Heat shrunk + shrinker | [€7.84](https://www.aliexpress.com/item/1005007094068304.html) | heat shrunk is used to insulate solder joints, you can use a hair dryer if necessary but it tends to heat, and risk damaging, everything around it.  
Solder sucker | [€2.35](https://www.aliexpress.com/item/1005006000431903.html) | Because we all make mistakes
Cable/zip ties | [€1.16](https://www.aliexpress.com/item/4000811286458.html) | to hold things together, and relieve strain - get the smallest ones.  
Velcro cable ties | [US7.65](https://www.amazon.com.au/VELCRO-Brand-Reusable-Fastening-Organizing/dp/B001E1Y5O6) | You can certainly get cheaper, but I keep coming back to these ones. 
FTDI programmer | [€1.28](https://www.aliexpress.com/item/1005007395673301.html) | For programming sonoffs
USB power supply | |
USB cables | | Make sure they will do data as well as power - USB-C and USB-A to whatever your laptop has
USBA-USBC adapter | [€0.92](https://www.aliexpress.com/item/1005007054537597.html) | My laptop is USBC (Mac) so these are helpful
I2C cables | [€2.34](https://www.aliexpress.com/item/1005001649158434.html) | You want SH1.0 4P for the lolin or Lilygo boards

## Parts for sensors
#### Development boards: 

See  [supported hardware](https://github.com/mitra42/frugal-iot/wiki/Supported-Hardware) where you will find a list of boards currently tested. There is a note at the bottom for recommended ones, and I would recommend getting a couple of each since there is nothing more annoying than frying a board, and not having a $5 replacement! Get three of the Lilygo T3S3 if you want to test LoRa mesh networking. I hope to source cheaper LoRa boards, and have a few brands on order, but nothing yet arrived and tested.

#### Sensors
This will depend what you want to measure.  I generally develop and test on the SHT30. I work on the cheap ones but for deployment prefer the Deeley or equivalent with about a 1 meter cable.  ENS160AHT21 is also good for broader air quality 

You will want at least one sensor that returns analog. I test on the soil meter. 

I am currently working to get a load sensor (200kg) working for cheap networked scales. 

See  [supported hardware](https://github.com/mitra42/frugal-iot/wiki/Supported-Hardware) for links

#### Actuators

I would recommend getting a few of the Sonoffs. The R2's work well, but are a small ESP8266 compatible chip, which has too small a memory so cannot be updated Over-The-Air, I have just bought some R4's which are ESP32 and will test.   R3's are apparently hard to program. 

See  [supported hardware](https://github.com/mitra42/frugal-iot/wiki/Supported-Hardware) for links

#### Enclosures

I have had good results with the range of ABS boxes from Vance. They come in different sizes, e.g. [61x36x22 for €0.30 plus shipping](https://www.aliexpress.com/item/1005008685113834.html) which is a good width for most development boards.  Because shipping costs more than the product on boxes, it might be worth looking locally, or buying a larger quantity. 

#### Power

Building a power solution is an evolving task (solar, battery, etc), please ping me if you are interested, otherwise everything above will work off USB power.

## Software etc.

While the system works on Arduino IDE, I recommend going directly to PlatformIO which is a (free) plugin for Visual Studio. There are videos online for installing it.

Developing for a library is slightly more complicated than for an application that just uses the library. Here is my setup - and if you find a better, or just alternative, way of doing it then please feel free to add it here. 

Open Visual Studio, click the Home icon (bottom left); `New Project`; call it Frugal-IoT-Demo (or whatever you want). 

Once the project opens, add files to data/wifi with the wifi routers you use frequently, you can flash to each of your devices, and they survive flashing new code

Then in your terminal cd into `lib` and `git clone https://github.com/mitra42/frugal-iot` (or use whatever you use for cloning Git repos).

Then, copy an example e.g. `<your project>/lib/examples/sht30/sht30.ino` to `<your project>/src/main.cpp`, you can edit this for your current application
AND copy `<your project>/lib/examples/sht30/platformio.ini` to `<your project>/platformio.ini` and edit it. 
about line 21: `src_dir = .` should be commented out as `; src_dir = .`
about line 79 in `lib_deps` comment out `Frugal_IoT` so that it uses the cloned git repo instead of installing an unmodifiable library.

Once done it should look somewhat like this ...

**Frugal-IoT-Demo** 
* `data`       Top of tree of configuration flashed to file system on device - overwritten during operations
  * `wifi`     Pre defined wifi access points - note these can be added to from captive portal
    * `_HOME_` File containing password of a router with SSID=_HOME_
* `lib`
  * `Frugal-IoT`     Cloned as noted above
    * `docs`           Obsolete and being merged into the wiki - ignore this directory
    * `examples`       Examples that ship with the library
      * `sht30`        Example for SHT30 sensors
        * `platformio.ini`  Specific configuration file with build instructions for the SHT30 example
        * `sht30.ino`  The main C++ file for the SHT30 example
    * `src`            The library source files - documented elsewhere **(TODO find where!)**
    * `library.json`   Update this if push a new version - used by PlatformIO
    * `library.properties` Update this if push a new version - used by Arduino IDE
* `src`
  * `main.cpp`       The app you are currently working on.
* `platformio.ini`   Configuration for the app you are working on, modified as noted above.

Sorry it is this complex, I haven't found a better way of working on github libraries within platformIO.

### Some problems we've seen in getting setup. 

These are necessarily brief answers, feel free to reach out if they are not clear. 

Error   |Explanation|Solution
--------|-----------|------------
'esp_pm_config_t' or 'WL_STOPPED' was not declared in this scope | Platform Espresso32 is out of date, they changed this and a few other fields|Update `platform` `expresso32` (see below)


#### How to fix the cases above
* **Update platform espresso32:** Home (bottom bar) -> Platforms (left of window) -> Espressif 32 (there are often two listed with same name, one with a version 54.x.x and another 6.11.0.   If that version is anything less than 6.11.0 it needs updating.   There may be an update button on this screen, otherwise click "Updates" (top of that window). (Also a good idea to update libraries).
* **Update libraries:** Always a good idea if seeing problems: Home (bottom bar) -> Libraries (left of window) -> Updates (top of that window). Update each of these one by one. 
 


**TODO document contributing your work back -- please ask if this note hasn't been removed yet and you want to contribute**
