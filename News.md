# Frugal IoT - News

A rolling log of news from Frugal IoT. 

### This first group of updates are pushed to the repos, but not yet in the latest release. 

TODO add KIYA

#### 19 Sept - Actuator support in deep sleep

Actuators are now supported in Deep Sleep, if they are on a supported pin, then they can optionally stay active during sleep. This has to be used with care, as for example a LED can stay on, or relay actuated. 

#### 17 Sept - Watching battery level

Nodes using Deep Sleep (`Power_Deep`) have, for a while, checked their battery level on waking and gone back to sleep for an hour if it is dangerously low and could cause brown-out.   This is now done for any node once per cycle, .

#### 15 Sept - Sensor_Voltage

Generic Analog sensors read the number returned by the `analogRead` function, however those values are not linear to the actual voltage.   ESP32’s include internal calibration of that curve which is then compensated for in the `analogReadMilliVolts(pin)` function. The new Sensor_Voltage class is probably a better class to use for sensors that return an analog value. 

#### 13 Sept - Actuator_Analog 

If you want to output a voltage, using either DAC (Digital To Analog Conversion) on boards that support it, 
or PWM on boards that don’t.  

* This is untested so far on physical hardware - feedback or bug reports are very welcome and will be prioritised.

#### 11 Sept - Soil Modbus 

Now that there is Modbus support, its fairly easy to add other modbus sensors, there is now support for common soil modes sensors.  

In the case of multiple sensors, these can be auto-provisioned. 

* This is untested so far on physical hardware - feedback or bug reports are very welcome and will be prioritised.

#### 9 Sept - Time setting on offered nodes

A node that can’t reach NTP - either because it is off-grid, or because it's on the LoRa Mesh, can now set its time through the captive portal  

#### 7 Sept - Invalid sensor detection

Sensors which were malfunctioning or not connected used to report invalid numbers - like 0°C, now they report “nan” which the User Interface should interpret and grey-out or otherwise indicate.

#### 30 Aug - Improved Admin controls

As part of moving to the new UI, the admin process has been cleaned up into a new page - accessed by the gear icon at the top right of the page. The same functionality is there, but its easier to access, especially on a mobile. 

<img width="168" height="174" alt="image" src="https://github.com/user-attachments/assets/e6afb530-fb08-4662-8b31-b704a35f7c8c" />


#### 29 Aug - Improved login process on server

The login screen for the server is now improved, previous it was just a name, password and registration tab, now it also has a "Forgot Password" process that uses the email address for a typical dialog the user should be familiar with. 

<img width="184" height="174" alt="image" src="https://github.com/user-attachments/assets/cf90bf3a-7ea6-4370-82b6-a4a58dd9d64d" />
<img width="129" height="174" alt="image" src="https://github.com/user-attachments/assets/2d389e2c-b274-4a1e-b268-231237948606" />

### Updates below are live on frugaliot.naturalinnovation.org and pushed to GitHub in the latest release on 15 August 2026

#### 28 Aug - New UI 

The UI has been completely updated, it now shows a bank of cards in summary, a card can be clicked to get the bar displays etc, and then flipped over to the back where settings can be adjusted. 

<img width="202" height="174" alt="image" src="https://github.com/user-attachments/assets/b50c54b3-5c5d-4d60-ac28-44d2ee39f114" />
<img width="202" height="174" alt="image" src="https://github.com/user-attachments/assets/0efe2f16-3a40-4fba-89ea-03149282d5ee" />
<img width="117" height="174" alt="image" src="https://github.com/user-attachments/assets/97d6ee5d-ce85-4949-8b00-2979346c32cd" />


TODO add photos

#### 26 Aug - Raspberry Pi Bridging

The local RPI based server can now bridge to a production server like frugaliot.naturalinnovation.org, this means a site could install a bunch of sensors and a RPI and operate locally while still sending data, and receiving commands, over the net when the net is up. 

Note: This does *not* store and forward sensor readings, so its not a remote logging setup (yet)

#### 22 Aug - SD card wear on server

SD cards are the normal storage mechanism for small devices, like Raspberry Pi, so version 1.1.19 of the logger significantly reduces the wear on the SD by caching in memory. 

#### 15 Aug - Raspberry Pi Installation

There is a longstanding project to create a fully local server, while not complete yet this has been moved forward with documented instructions `INSTALLATION.md` and some support scripts to support Raspberry Pi's (4 or later and possibly Zero series).  

#### 12 Aug - better Arduino IDE support

While we still recommend using PlatformIO (A VScode plugin) this release has better support for Arduino IDEs and includes `script/arduino_compile.bash` for testing Arduino compiles without the Arduino environment. 

#### 10 Aug - more sensors

Support has been added for a number of sensors including:
* Ultrasonic range e.g. for depth measurement (untested)
* BMP280 (temperature, pressure)
* BME280 (temperature, humidity, pressure); (untested)
* BME680 (temoperature, humidity, pressure, VOC);
* AHT20 (temperature, humidity)
* AHT21 (temperature, humidity)
* Dissolved Oxygen;  (untested)
* INA219 (voltage/current/load monitor)  (untested)
* examples for a number of analog connected sensors added to the commonroom example (TDS & PH)

To add the Ultrasonic sensor required adding modbus support, which should make it easy to add Modbus based devices. 

Some of these have been added without access to the physical hardware, and I would appreciate any reports of problems, or success.

#### 21 July - mDNS 

mDNS is a method where devices on the same WiFi network can find and communicate directly without going to a server. I've added mDNS support so if a device spots another on the local network it will automatically forward any relevant subscriptions or messages directly over WiFi as well as sending them to the server over either MQTT or LoRaMesher.  This is particularly useful in the case where the MQTT server might be down or your Wi-Fi connection to the Internet is down, and you still want to have, for example, a control algorithm or remote display work locally. 


#### 9 July - Small OLED display

There is a super cheap, and small OLED display that is 72x40 pixels.  It is too small for most uses, but allows an affordable way to have a local reading on a sensor.  Its software interface is however bizarre, requiring writing at somewhere other than the usual X=0 Y=0 coordinates. The OLED drivers have been rewritten to handle this. I have seen these boards as cheap as €3.34 including shipping making it feasible to add a local display. One point to note these boards have really poor WiFi antennas so need to be operated somewhere with good WiFi strength.  There are multiple clones of the board so shop around, and as usual see "[Supported Hardware](https://github.com/mitra42/frugal-iot/wiki/Supported-Hardware)" for the full list. 

<img width="237" height="303" alt="image" src="https://github.com/user-attachments/assets/e1da2116-7e36-4027-99d6-3bee8a73b916" />

#### 7 July - BH1750 light sensor

The BH1750 sensor code has been in Frugal-IoT for a while, but this release improves it and also adds an exponential display for it on the UX.

<img width="171" height="145" alt="image" src="https://github.com/user-attachments/assets/6df7a0af-f93c-4915-8f77-fb06b296d2bf" />

#### 5 July - Admin tools 

There have been a number of improvements to the Administration interface.  On the dashboard, anyone with administration permissions should now see the ability to upload OTA files, manage permissions, and see a list of nodes in their project (with more admin options to be added to that table of nodes later). 

#### 2 July - Dashboard examples

<img width="319" height="385" alt="dashboard" src="https://github.com/user-attachments/assets/99c889f3-2c33-405d-a16e-85fedfb36385" />

I've built a simple, but very different, dashboard as an example of what can be done, its accessibility from the [front page](https://frugaliot.naturalinnovation.org) down at the bottom.

#### 15 Jun - GPS support

TODO add photo

I have added support for GPS. There is are `[sensor_gps.cpp](https://github.com/mitra42/frugal-iot/blob/main/src/sensor_gps.cpp),[.h](https://github.com/mitra42/frugal-iot/blob/main/src/sensor_gps.h)` files and [examples/gps](https://github.com/mitra42/frugal-iot/tree/main/examples/gps) that just reads the GPS and displays on the OLED.

For now it is only tested on the Heltec WiFi LoRa V4 which comes with an optional Quectel L76K GPS. The communication looks standardish and the library looks like it would support other devices.


#### 13 Jun - Support a carousel of displays

Added a simple structure `control_carousel` which, when hooked to a button and two alternative displays will cycle through them, for example I have a Heltec device setup with the default display being the temperature and humidity from another device, but pushing the button switches to the Loramesher debug display. 


#### 9 Jun - Support for common I2C LCD 

<img width="302" height="290" alt="image" src="https://github.com/user-attachments/assets/4a0c3a22-d7f5-491c-adce-ccf19fd3cfc7" />

I've added support for this common LCD display - at around [USD 3](https://www.aliexpress.com/item/1005006100081942.html) it works well where a high visibility LCD is needed and where a OLED might be too small, or too expensive. 

Support consists of the usual `actuator_lcd` files and `examples/lcd` which adds a simple control that displays temperature and humidity from another device. 

There is a new tutorial at [Build a remote LCD display](https://github.com/mitra42/frugal-iot/wiki/Building-a-remote-LCD-display)

I would love to see someone develop a simple UX based on this and the `sensor_button`

#### 6 Jun - Power management improvements

There have been some significant improvements to power usage, most sensors now allow for the definition of power pins, so that the sensor can be powered up before the reading is taken and then powered down after. Especially in "deep sleep" this significantly reduces consumption. 

For example using 
```
frugal_iot.configure_power(Power_Deep, 600000, 30000) # Reading every 10 minutes, staying alive 30 seconds to send and receive data. 
```
instead of 
```
frugal_iot.configure_power(Power_Loop, 10000, 10000) # Reading every 10 seconds
```
in your main.cpp can reduce power consumption by a factor of about 20, making it feasible to use really small batteries.

Adding this should be as easy as for example defining in `platformio.ini`
```
    -D SENSOR_SHT_POWER0_PIN=38
    -D SENSOR_SHT_POWER3v3_PIN=21
```
Not all the examples are updated to do this, but wee `examples/agri` for the most complete example.

In addition, there is now a battery sensing component to power management. When a device powers up (for example, from deep sleep), it will check the battery level. If it is below a certain threshold, it will go back into deep sleep for another hour. This is to make sure that devices don't lock up into what's called a brown-out condition as the battery slowly discharges. 


#### 18 May 2026 - An example application in drying compost toilet waste 

Mitra was in Kisumu Kenya to meet with KIYA as a potential application for Frugal IoT.  

[KIYA](https://www.kiyainitiative.org/) take waste from compost toilets (the result of a successful WASH program by "Fresh Start" in the area). They dry the solid waste in a two-stage process, pyrolise it into biochar. They precipitate Struvite out of the liquid waste, and use it to charge the biochar with nutrients.  This is not well understood process, but it needs instrumentation to be both effective and safe, since they are dealing potentially with human pathogens. 

We also identified a local technically capable partner [Fablab Winam](https://fablabwinam.org/) who have the skills necessary to build sensors and are already doing good work, for example with a smart waste bin. 

This is a great model scenario for Frugal-IoT, a locally identified need, and a local technically capable partner.  Its still early days, but hopefully we can announce a first installed sensor soon. 

#### 14 May 2026 - Manor House tech for agroecology gathering

Mitra presented today to an excellent gathering  on technology for agroecology organized by IDEMS and INODEMS in Kitale in North-East Kenya. The gathering brought together a select variety of practitioners from across Africa, and from NGO, activist, and government sectors, along with a few internationals. The gathering focused on issues such as how to effectively support farmers in under-resourced settings, on data sovereignty and on responsible use of AI. Mitra presented on Frugal IoT which generated a lot of interest. There are a couple of Kenyan developers now starting to experiment with Frugal IoT who I'll announce later. 

Here's the [presentation](https://docs.google.com/presentation/d/1tKss5P7j9kcccj8IyUrATOYzi71bvyRgMlt8BhCgWNM/edit?usp=drive_link), though it would make more sense with the audio which wasn't recorded. 

#### 1 May 2026 - new LoRaMesher integrated

Jamie at LoRaMesher has been working on an improved version, that uses TDMA for a much more resilient mesh. We've collaborated closely with him to make sure it works well with Frugal IoT, which has a slightly different set of requirements to his test cases. 

The 0.0.19 version of the Frugal IoT library now integrates a beta version of LoRaMesher 1.0.0 and will integrate the release version soon. It is noticeably better than previous LoRaMesher versions. 

#### 19 April 2026 - Roll ups

The node UI now shows what I call roll-ups, where the data from a module is simplified in its title. For example

<img width="266" height="52" alt="image" src="https://github.com/user-attachments/assets/be3e3b51-f125-4c97-9c41-1b475bfcf8e6" />

#### 5 March 2026 - New home page

<img width="195" height="147" alt="FrugalIot_home" src="https://github.com/user-attachments/assets/d6ad7bf6-a52a-4f1f-ba30-3f15cb55852b" />

The ugly home page is now gone :-) Replaced by a more aesthetic design

#### 24 Feb 2026 - Architectural change to configuration

This won't be visible to anyone but developers, but now the Logger, Server, and Client all use the same configuration files, making adding new modules and topics for new sensors, controls etc easy.

#### 23 Feb 2026 - Client improvements

A few changes to the client including:

* better graphing of boolean values make it clearer how, for example, your fan related to the temperature. 
* displaying and changing the `manual` state of a Sonoff

#### 16 Feb 2026 - Admin dashboard

<img width="33%" alt="image" src="https://github.com/user-attachments/assets/e4695724-b7be-44bb-bcf0-c55e780ee500" />

The admin dashboard is now live, the  allows Administrators to control who can access certain functions, in particular who can `OTAUPDATE` i.e. upload new versions to their devices. 

#### 11 Feb 2026 - Working again on Arduino IDE

All of the developers AFAIK are using PlatformIO, but I still here newbies wanting to use the simpler Arduino IDE. I ran some tests, and some of the recent code exploited features only on PlatformIO, especially application-wide `#define`. I built a python script (OK - confession, I used Claude to do so!) that builds a new platform.h file for each example, allowing them to compile properly on Arduino IDE. 

If there are further problems on Arduino IDE, please raise a [new issue](https://github.com/mitra42/frugal-iot/issues/new), as without our attention drawn to it, we'll most likely miss them. 

#### 7 Feb 2026 - Welcome new contributor Yousef Hindy - with a climate contro

I want to welcome a new contributor - Yousef Hindy, he has added a climate control [`examples/climate`](https://github.com/mitra42/frugal-iot/tree/main/examples/climate) which demonstrates how someone can easily build their own control class, hook it to some inputs and outputs. 

The contribution was particularly useful in surfacing some limitations in the ability of third parties to add elements which need new UI - still working on fixing that.

#### 7 Feb 2026 - Mobile graphing

<img width="39" height="20" alt="image" align="left" src="https://github.com/user-attachments/assets/17a935e0-36c3-4597-aed5-718f9e261543" />

A new version fixes a problem with mobile graphing, where the graph was really small - its now quite usable, try it out! Click the graph icon on any value or values and watch the graph build. Click the fat left-arrow to get historical data.

#### 4 Feb 2026 - Agriculture sensor.

<img width="33%" alt="Agriculture Sensor in planter" src="https://github.com/user-attachments/assets/6257eca4-65b6-42d9-bef6-df99e3bc6ccb" />

Building on some of the ideas from Graam Disha's Varta project, I've added [`examples/agri`](https://github.com/mitra42/frugal-iot/tree/main/examples/agri) which combines atmospheric temperature and humidity (SHT3x or SHT4x); Soil temperature (DS18B20) and Soil Moisture.  It can also test the battery voltage, as - in most cases - this will be deployed with solar and battery.

#### 5 Jan 2026 - Progressive Web App

Yash from SwayAlgo has added Progressive Web capability.  The website can now be saved to the home page on phones, and then run just like any other app. 

On an iPhone - click the "..." then "Share" then"..." then "Add to Home Screen". You should see the new icon, and can open that directly in future.  

On Android - it appears to be "Add to" then "Home Screen" 

#### 4 Jan - Icon for Frugal-IoT 

<img width="192" height="192" alt="icon-192x192" align="right" src="https://github.com/user-attachments/assets/18caa911-42b1-4592-b4d9-192765f40c7d" />

We now have an Icon, the idea is to show the world, regenerative agriculture, and a circuit board. I like the sketch character of it, as, at least to me, it suggests something we do ourselves. 


#### 26 Dec 2025 - Sonoff buttons

Buttons are tricky to work with - the devices typically only have one, so the UX has to be carefully thought through. I have no added a button control on the Sonoff which works as follows. 

* Its integrated into the Control that was already in the Sonoff that turns the device on or off based, for example, on temperature or humidity. 
* A single click toggles the on-off state and sets the Sonoff into Manual mode. 
* The LED indicates when the device is in Manual
* A long click toggles between Manual and Automatic mode. Going from Automatic to Manual should not change the on/off status, but going from Manual to Automatic should make it calculate what the current of the device is and set it. 

Intuitively this works how you would expect. The exercise was useful as it should make it easier to define button controls. 

Ongoing: [Issue#187](https://github.com/mitra42/frugal-iot/issues/187) add UX so the extended Hysterisis Control can be switched in and out of auto from the browser and/or captive. 


#### 18 Dec 2025 Sensor validations

In field trials we notice sometimes some odd readings, often this is just after a device has power-cycled and the sensor has not stabilized yet.  There has been a hook in the code so sensors can check readings, but not widely implemented. DS18B20 (soil temperature)and BH1750 (light) and SHT (Temperature and Humidity) now ignore obviously bad readings. 

#### 15 Dec 2025 - field demonstration of Varta device

Varta's device reached a big milestone today, with a demonstration at the University agriculture research plots of their device. This is the first device built by a third party on top of Frugal-IoT. In the process they added a new sensor (DS18B20 for soil temperature), and built a solar power supply based on parts available in India. 

Video of demo: [<img width="343" height="326" alt="Video of demo" src="https://github.com/user-attachments/assets/12d6ab5c-46fe-415e-bf17-8145fd111497" />](https://www.youtube.com/watch?v=PvZAJBtAw7o)

#### 11 Dec 2025 - Hindi and other non-latin characters in the captive portal

While there were translations in the device into Hindi, the characters were turning up in a strange font on iPhones. This is now fixed and should work on any iPhone (and probably on Androids) 

Ongoing: Add screenshot

#### 8 Dec 2025 - Firebase support

The frugal-iot-logger now supports live export to Firebase (in addition to Google Sheets). GDT's Varuna project are using it to move data across to an app that farmers will use. 

#### 4 Dec 2025 - Added support for Heltec LoRa board

<img width="208" height="236" alt="image" src="https://github.com/user-attachments/assets/815160bb-b201-492b-851f-de8d8a73c340" />

The Heltec is a nice LoRa board, very similar to the LilyGo T3S3, its a little more expensive, but can be bought with a nice shell that may make it suitable for other projects. 

See [Supported Hardware](https://github.com/mitra42/frugal-iot/wiki/Supported-Hardware) for the full list of boards currently supported. 
See [Issue#176](https://github.com/mitra42/frugal-iot/issues/176) for work to support more functionality on the board, or any problems you find. 


#### 3 Dec 2025 - Added support for Sonoff Basic R4 WiFi switch.

<img width="33%" alt="Sonoff Basic" src="https://github.com/user-attachments/assets/f10e4f24-a24c-40cf-b8e7-446d2349eaad" />

I love the Sonoff switches as a safe way to control mains-powered devices (fans, lights etc), *but* the Sonoff Basic R2 only has 1Mb of memory, so cannot support OTA (Over The Air updates). The newer R4 device is now supported. See [Programming a Sonoff](https://github.com/mitra42/frugal-iot/wiki/Programming-a-Sonoff).

Ongoing issues: I want to add some great button control to it - other Sonoff specific discussion at [Issue 108](https://github.com/mitra42/frugal-iot/issues/108).

#### 22 Nov 2025 - Support for DS18b20 temperature sensor - for soil temperature monitoring

<img width="33%" alt="Weight Sensor" src="https://github.com/user-attachments/assets/8f035585-10d8-450b-9e71-998797b04a63" />

While the SHT30, is great for many applications, the holes in the casing (to allow for humidity measuring) make it inappropriate for situations where it will be immersed. For this the DS18b20 looks like the right solution. 

GDT added support for this sensor for their Varta project, and it is now in the main library. 

#### 22 Nov 2025 - Support for Node MCU Wroom board - easily available in India

<img width="33%" alt="Weight Sensor" src="https://github.com/user-attachments/assets/88937dfd-f6eb-49bd-90cc-eb35cf5a3eb8" />

For people purchasing in India, a lot of the boards cheaply available on AliExpress are not available. Taruun at GDT has confirmed that the Node MCU Wroom32S works well and the board spec has been added to the examples 

#### 13 Nov 2025 - Support for SHT4x confirmed. 

Graam Disha Trust, who are building a system for smallholder farmers, bought SHT40 sensors instead of SHT30s. It turns out that along with being a physical improvement, they are not compatible with the SHT30 libraries. This is now fixed, and Taruun at GDT has confirmed its working well, so SHT40's can now be used in devices. 

#### 12 Nov 2025 - support for Over The Air updates
<img width="33%" alt="OTA admin interface" src="https://github.com/user-attachments/assets/ceb33742-df0f-48dd-90c8-8a6ece054aec" />

People with the appropriate permissions can now upload binaries and have devices in the field automatically update Over The Air "OTA". New Releases can be targeted to single nodes, or all nodes of a certain type. 

Ongoing issues: There have been some problems on really small devices - like Sonoff's hopefully solvable. 

#### 11 Nov 2025 - WiFi strength and SSID

The drop-down on the UX now shows WiFi single strength, and which WiFi SSID it is connected to, this may help with debugging intermittently connecting sensors. 

#### 11 Nov 2025 - smarter Captive portal.
<img width="33%" alt="Captive portal showing SHT" src="https://github.com/user-attachments/assets/c586aeec-f119-42cb-aa51-d541fa8a9bff" />

I've been gradually improving the captive portal, that the user sees if they connect their phone to the device's WiFi. 

It can now display data from any of the sensors, and its much smarter now, allowing individual parameters to be configured without redrawing the screen. For example this is used for "Tare" and "Calibrate" for the Load Cells and Soil meters. 

#### 10 Nov 2025 - simple and affordable networked scales

<img width="33%" alt="Weight Sensor" src="https://github.com/user-attachments/assets/99c45980-ab22-4578-b2ae-241913374b22" />

There has been support for load sensor's in Frugal IoT, but AFAIK this is the first device built with it. Its a simple scale, using a piece of plywood mounted on a set of four load-sensors. Total build cost is under €10, and requires minimum skill.  We know of one project planning to experiment with this soon. 

The device can be field calibrated from the captive portal, as long as a suitable known weight is available. 

See [Building a weight sensor](https://github.com/mitra42/frugal-iot/wiki/Building-a-weight-sensor) for instructions. 

Ongoing issues: There seem to be some fluctuation of measurements, with about 2% variation between readings.

#### 25 October 2025 - Support for OLED display

Sometimes you want to see what is happening locally on the device, and boards such as the T3S3 have built in OLED displays.   Frugal-IoT now has support for managing that display. The `examples/sht30` will now drive an OLED display if it finds one, displaying temperature and humidity live. 

Ongoing issues: The color control doesn't seem to work (yet) on T3S3. Also, this will probably need some modifications to drive OLEDs on other boards.  

#### 1 October 2025 - PlatformIO and Arduino "library"

To make it easier for developers, Frugal-IoT is now available in both PlatformIO and Arduino IDE library management tools. This means a developer can write an app in just a few lines, leaving it to their IDE to manage libraries and dependencies. 

Ongoing issues: We are not aware of anyone using Arduino IDE actively, so while it has been tested, there is a risk of bitrot breaking something, and it not being noticed. 

#### 27 Sep 2025 - Deep Sleep support - power management.

Sensors like the ESP32 can enter a deep sleep mode where power consumption is dramatically reduced.  There is now some support (by changing the power mode in your `main.cpp`). Its not perfect, but it should allow experimenting with, for example, waking up once an hour - taking a reading - and going back to sleep. 

Ongoing issues: Deep sleep is really dependent on the boards, and we anticipate having to tweak it as we learn how certain boards work, or don't work with deep sleep. 

#### 10 Sep 2025 - support for BH1750 light meter and other exponential measurements. 

The BH1750 is a common light meter, that can be purchased in a number of physical structures.  Frugal-IoT has had some support for the meter for a while, but the linear graphics in the UI didn't lend themselves well to display something like `lux` which is an exponential measurement.   This has now been fixed, and any sensor type can now be configured for exponential measurement, making the BH1750 a lot more useful. 


## Earlier Updates

* [September 2025](https://github.com/mitra42/frugal-iot/wiki/Frugal-IoT-Update-September-2025);
* [March 2025](https://www.naturalinnovation.org/files/Frugal%20IoT%20Update%20March%202025.pdf);
* [December 2024](https://www.naturalinnovation.org/files/Frugal%20IoT%20Update%20December%202024.pdf);
