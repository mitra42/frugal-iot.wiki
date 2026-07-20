# Frugal IoT  - building a temperature / humidity sensor

These instructions are fresh - if they are not clear, feel free to open an issue and ask questions, this will help me refine the instructions.

#### Contents


This is a, hopefully, simple guide to building, configuring, and using, a simple sensor. 

Its primary limitations is that it requires WiFi and USB power, there will be other solutions without those constraints. 

In particular - look at [Power Design](https://github.com/mitra42/frugal-iot/wiki/Power-design)

With practice it takes me around 5 or 10 minutes to make AND flash each sensor.

* Parts needed
* Tools needed
* Construction  (antenna hole, notch for USB & sensor
* Programming
* Setting up

## Parts needed (details below)

| Part                      |Typical cost|
|---------------------------|------------|
| Dev board                 | €1.76-4.07 |
| SHT30 or SHT4x sensor     | €0.90-2.67 |
| Enclosure                 | €0.31      |
| USB cable                 | €0.80      |
| USB Power supply          | €0.50      |
| ========================= | ========== |
| Total.                    | €4.27-8.34 | 

## Tools needed 

* Soldering iron - to solder the sensor cables to the dev board
* Drill if want a hole for an antenna
* Sharp knife to cut notch in enclosure

#### Dev board

I’ve built these with a variety of boards. 

My current favourite is the S2 Mini or the SuperMini, both of these also have good performance when running in power-minimizing situations, such as on solar or battery. 

I've also built a few on D1 mini Pro v4, which is as ESP8266 board that used to be cheaper than ESP32s. There are a number of boards calling themselves D1 mini Pro other than the one from Lolin, and I like [this clone for €4.07](https://www.aliexpress.com/item/1005006291119196.html) because of the external antenna (note the newer [Lolin D1 mini Pro V4 €3.35](https://www.aliexpress.com/item/1005006646556156.html?) does not have external antenna). 

See the full list in [Supported Hardware](https://github.com/mitra42/frugal-iot/wiki/Supported-Hardware), which also has suggestions on which board to choose for which use. I have built almost identical sensors using the D1 mini V0 and V4 boards; and the C3 pico and S2 mini, the Supermini and the D1 pro V2 (which needs a larger box).

#### SHT30 or SHT4x Sensor

The SHT3x & SHT4x sensors are ubiquitous and come in a lot of different forms

Most sensors come with a default address of 0x44, though Lolin's D1 Shield boards default to 0x45, but these are also more expensive for no good reason.

So far I've tested and like - for different reasons - a number of SHT3x and SHT4x sensors. Unless its for use in a protected environment, I typically pick one of the Deeley, or similar, sensors on a 1M cord. 

<img width="293" height="183" alt="image" src="https://github.com/user-attachments/assets/711f05bb-4558-45b2-8664-91551ba382b9" />

| Sensor | Purchase | Connection | I2C Addr | Protected | Notes |
|--------|----------|------------|----------|-----------|-------|
| SZHJW  | [SHT30-D for €0.90](https://www.aliexpress.com/item/1005005142437608.html) | holes | 0x44 | No | Cheapest I have found |
| Deeley | [~€2.67 at 10x](https://www.aliexpress.com/item/1005008100316660.html) | 1 metre cable | 0x44 | Yes | Really nice for remote probe or through wall |

There is a longer list at [Supported Hardware](https://github.com/mitra42/frugal-iot/wiki/Supported-Hardware#sht---temperature-and-humidity-sensors). 

The difference between different models is for the temperature range they support. For most (atmospheric temp/humidity) they all work, but check the specifications if pushing the limits either hot or cold. 

Note, for some reason, the SHT series are in fairly short supply, so prices vary a lot. 

#### Enclosure

Any box should work - depending on the physical situation of the sensor. I’ve been using Vange Moulding’s ABS boxes because ABS has some (though not perfect) UV resistance. For this project I use either [61x36x22mm at €0.31](https://www.aliexpress.com/item/1005008685113834.html) which has a mounting hole; or the same size box [without the mounting](https://www.aliexpress.com/item/1005006279556501.html). 

#### USB cable 

I leave a USB cable plugged into the device. You’ll want one that is data+power for programming, but a simpler power-only one is sufficient once it has been flashed. 

#### USB power supply

For the simplest project plug into a wall-mounted USB charger, any you have handy should work fine 

#### Solar and battery power

See [Power Design](https://github.com/mitra42/frugal-iot/wiki/Power-design) if you want to power with solar and a battery. 

## Construction

#### Enclosure preparation

If you use the ABS box, then it needs three cutouts.
* A notch for the USB cable to exit through, I cut a small notch in the box, and then cut back the lip of the lid.  I use a box-cutter heated over a gas burner, but it can also be done cold. 
* A tiny notch in the opposite end for the SHT30 cable, again cut back the lip of the lid. 
* A hole for the antenna - select a drill just slightly larger than the screw shaft.

![IMG_1910](https://github.com/user-attachments/assets/706865f1-fe3a-40e1-9a98-259d917ba061)
![IMG_1913](https://github.com/user-attachments/assets/47f72104-c954-49a9-b471-55ad0b55fb84)

#### Wiring

The SHT has to be connected by 4 wires to the dev board as in the following table. The actual pins on the SHT30 varies depending on which you use, but are always labeled. 

| SHT30  | D1 Mini Pro | or S2 mini |
|--------|-------------|------------|
| 3V3.   | 3.3V        | 3v3        |
| GND    | GND         | GND        |
| SCL    | D1          | 35         |
| SDA    | D2          | 33         |


It may not be necessary but notice how I use adjacent holes for strain relief. 

The USB cord is just plugged in, it’s half in place by the walls of the box. Use blob from hot glue gun to seal the hole if you like, but I haven’t found it necessary. 

This one is a D1, and I did the strain relief by threading the wires through adjacent unused holes. 

![IMG_1912](https://github.com/user-attachments/assets/5f0ab9c4-862f-4efb-bafd-7eb560365ec8)

This is dependent on wire and hole size, so for this one on a S2 mini, I looped the wire back and secured with a twist-tie. 

DO NOT SKIP STRAIN RELIEF - its the most common cause of failures.

<img width="320" height="259" alt="IMG_0621" src="https://github.com/user-attachments/assets/5099e102-4b14-4268-a5dd-09509f6fbac6" />

#### Mount parts

The parts fit together as in the photo. 

* If you use the Deeley SHT30 or SHT40 then its cord runs through the enclosure and extends to the sensing point. Here you see a loop for the USB cord as well.

<img width="320" height="169" alt="IMG_0620" src="https://github.com/user-attachments/assets/2f70b0c5-d5bf-43eb-94b3-eba38262a13d" />

* With the board mounted sensors, they need to be mounted externally. This can be affixed however convenient, I find that tying a knot in the wiring just inside the enclosure can be sufficient, but I haven’t done this in a location exposed to moisture. I have tried mounting inside with holes in the lid, but I have not succeeded in having sufficient ventilation to ensure temperature inside matches the outside, while still protecting from the elements. 

![IMG_1914](https://github.com/user-attachments/assets/ce41bfc4-4d5b-4eec-a0cc-ab3037c7a24a)

### Programming. 
Follow the instructions at [Programming and Configuring a Device on PlatformIO or Arduino IDE](https://github.com/mitra42/frugal-iot/wiki/Programming-and-configuring-a-device-on-PlatformIO-or-ArduinoIDE) to set it up.

### Trouble shooting

I see a number of common mistakes (and have made all of them myself).

First thing is to recompile while defining `-D SENSOR_SHT_DEBUG` then watching the terminal. Unfortunately the most common three issues all look the same in the console i.e. no response from the sensor. 

* Forgetting to `-D SENSOR_SHT4x`. While if you have any of the SHT_3x the library will detect which it is, it cannot spot the SHT_4x so this has to be defined in your platformio.ini 

* Wrong wiring. The documentation is often not clear, and there are almost identical products with different wires. If you reverse SCL and SDA you will get no data.

* Bad wiring. Check and recheck the connections, and dab with the soldering iron if unsure. 

### Getting help

If you get stuck - please [open an issue on Github](https://www.github.com/mitra42/frugal-iot/issues/new). you will need an account, but its free. 
