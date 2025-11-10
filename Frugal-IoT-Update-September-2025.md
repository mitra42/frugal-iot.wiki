# Frugal IoT \- Update \- September 2025

_Mitra Ardron 15 September 2025_

Hi \- sorry for the long gap since March, I’ve had my head down making progress with the technology, and got behind on documentation and updating people. 

As usual, this document is addressed to people with a really wide range of technical capabilities, so apologies in advance if it goes into too much, or too little detail. I am always happy to answer questions, or provide more detail. 

Ping me at [mitra@mitra.biz](mailto:mitra@mitra.biz) or on Whatsapp \+15104231767 or if you are on Github you can open a [new issue](https://github.com/mitra42/frugal-iot)

This quarter’s progress has been in a few areas

* Getting the nodes to mesh \- allowing coverage of larger areas beyond WIFi  
* Adding more sensor types \- like tVOC, weight and light levels  
* Creating a usable control widget \- so for example a fan can easily be controlled by temperature  
* Adding a captive portal to allow more functionality when not connected to the net.   
* And lots of structural changes to make the library more suitable for further development.

We are going back for round two of the pilot with Magi Farm, and adding in a regenerative agriculture project in India; and a project for remote weighing in Indonesia.  Hopefully more partners to come. 

We still need support

* More developers to help build the platform  
* More partners who want to use Frugal-IoT to develop their own projects.  
* And some financial support as it is all currently all funded by me. 

- Mitra

More detail below …. 

## Support for LoRa mesh networks 

This quarter’s biggest progress has been made on communications. One of the key challenges of affordable Frugal IoT, especially for outdoor applications like Regenerative Agriculture, is the absence of WiFi.  

One solution to this is GSM, but that brings with it data costs and the challenge of managing SIM cards across a wide area, and we’ll explore this later.

Potentially the best alternative is a low-bandwidth radio standard called \`LoRa\`. LoRa boards are widely available from around €10-20. However, typically LoRa is designed for either western urban environments where there are networks available, or for places with a high density of nodes within about 1km radius, of ‘LoRaWAN’ gateways that often cost around €200-600,  Neither of these situations work well for typical Frugal IoT applications. 

<img width="500" height="500" alt="image" align="right" src="https://github.com/user-attachments/assets/f7e00a1c-7f3e-4950-9c7e-ed63c9aa7da2" />

The solution is to mesh the radios.  Sensors pass messages through other sensors in a “mesh” until they reach a sensor in range of WiFi.  There is a popular solution (like Meshtastic), but it is designed for disaster, person-to-person communications, rather than for sensor networks, and is not easily integrated with.

Instead we were able to collaborate with a spanish open-source system called LoRaMesh and build it into Frugal-IoT. 

Nodes with suitable modems can now seamlessly integrate into a mesh as long as one has access to WiFi. The mesh configures itself without any technical assistance, and automatically routes through one or more WiFi connected nodes. 

That might sound abstract, but it means that applications with sensors a few hundred meters apart (for example a set of farmers around a village) could now be much much more affordably connected.  

For the technically minded this is MQTT over LoRa and we haven’t seen any other project which has that capability. 

We need to do some work on the range \- currently with even the cheapest of nodes, and a 30mm antenna, poorly installed, we are seeing ranges of more than 500m, possibly a lot more in better situations. 

Next steps ….   
We need to test the nodes further to see the range in a variety of landscapes, and try a range of antennas to find the right balance of cost and performance for different situations. 

## Support for more Sensors 

The supported sensors has been expanded a little \- it now includes 

* SHT \- Temperature and Humidity  
* DHT \- Temperature and Humidity  
* BH1750 \- light levels (lux)  
* ENS160-AHT21 \- AQI, TVOC, CO2E and Temperature & Pressure \- this is your classic air quality set except for particulates.  
* HX711 \- Weight, this hooks to cheap load-cells allowing affordable, connected, scales.  
* Buttons \- including single, double, long click etc \- but we haven’t yet tested this much in practice.  
* Soil Moisture  
* Most other analog sensors \- including calibrating them via the phone or UX.

More importantly the library has been restructured to make it really easy to add new sensors \- it typically takes under a day to get a new one working.  

Please check the Wiki for an up to date list of [supported hardware](https://github.com/mitra42/frugal-iot/wiki/Supported-Hardware)

I’m currently adding documenting to the wiki to make it easier for other developers to add sensors, and will happily support any developer who runs into challenges.. 

<img width="212" height="301" align="right" alt="image" src="https://github.com/user-attachments/assets/43b26501-d596-45a5-b60c-71af86c62301" />

## Simple Controls

Many applications require not just sensing, but controlling.   
In the example here, one of the SonOff wifi relays has been setup to receive values from a SHT temperature sensor, and turn a fan on when temperature exceeds 33°C and turn it back off when it goes below 27°C.

These controls can be added to any device with one line of code, and then controlled through the UX on the user’s phone.

It is also fairly easy to add custom controls \- for example to set the fan dependent on temperature and humidity average across multiple devices would be simple.  

I still need to document this process, but in the meantime will help any developer to get the result they need. 

<img width="212" height="301" align="left" alt="image" src="https://github.com/user-attachments/assets/9e9a7693-9948-4a66-9438-1dad3f53d7fc" />

## Captive portal

The captive portal has been rebuilt to be much more functional in two ways.  Each device has an accessible WiFi access point that a nearby phone can connect to. It functions like those pop-ups when you connect to a WiFi that needs a username & password to connect. 

Typically this is used for configuration, and parameters for a sensor can now be set  either from pre-loaded data, or  via the captive portal, or via the UX 

The device remembers any WiFi network it is configured for \- in much the same way as your phone or laptop does. 

Sensors can now also put data onto that portal, so that when there is no internet the current result can still be read. Notice on the screenshot the temperature and humidity. 

Actuators can also use the portal \- so for example I can directly connect to my Sonoff and turn it on or off even if the net is down. 

## The Core Platform \- now a library.

I’m happy with progress made to restructure the Core Platform, it is boring and mostly invisible work, but I think huge strides have been made to making the platform usable, and a good base for future development.

In particular, it has been reorganized so that its structure fits more closely to Arduino and PlatformIO norms.  This was a result of talks with potential developers, despite being seriously inexperienced they were learning from places like ChatGPT and my earlier, easier to configure structure, was not useful if the advice the novice developers were getting didn’t align with it. The device side of the platform is now a standard  library that works on both the recommended PlatformIO development platform and the legacy (but used by beginners) Arduino IDE.  

There are a heap of examples, in the library and just as an example, this is all the code needed for a SHT temperature and humidity sensor, which can connect to multiple WiFi’s and the platform. 

```
\#include "frugal\_iot.h"  
System\_Frugal frugal\_iot("dev", "developers", "SHT30", "SHT30 Temperature and Humidity Sensor"); 

void setup() {  
  frugal\_iot.pre\_setup();  
  frugal\_iot.configure\_mqtt("frugaliot.naturalinnovation.org", "dev", "public");  
  frugal\_iot.configure\_power(Power\_Loop, 30000, 30000);   
  frugal\_iot.sensors-\>add(new Sensor\_SHT("SHT", SENSOR\_SHT\_ADDRESS, \&I2C\_WIRE, true));  
  frugal\_iot.setup();  
}  
void loop() {  
  frugal\_iot.loop(); // Should be running watchdog.loop which will call esp\_task\_wdt\_reset()  
}
```
See the [fully commented example](https://github.com/mitra42/frugal-iot/blob/main/examples/sht30/sht30.ino)

There have been a number of other structural changes that make the platform more robust and scalable. 

The library is now available in the public repositories of libraries for both PlatformIO and Arduino. 

## Google Sheet Integration

While there is a functional graphing UX, and downloadable CSV files, some potential partners have expressed a need for data to be continuously added to a Google Sheet. This example is showing live data from a sensor. 

<img width="100%" alt="Screenshot 2025-10-04 at 11 59 22 am" src="https://github.com/user-attachments/assets/63409fd6-6551-4481-8692-87526a461be8" />

<img width="468" height="611" align="right" alt="Screenshot 2025-10-04 at 12 02 41 pm" src="https://github.com/user-attachments/assets/1c1efbfc-d6b2-4e92-b633-e8fcf7789f6f" />

## Multilingual

Both the UX and the Node’s Captive Portal are now multilingual,- This, for example, the mobile interface in Hindi, note the captive portal in the screen above is in Banasa Indonesia.  

Adding new languages is trivial 

## Support for more dev boards. 

With testing on ESP-S2, ESP-C3, Several kinds of LilyGo’s LoRa boards, ESP8266 based boards like D1 and D1-Mini, It is clear that the code will run well on any of this family of processors. 

We have not yet seen a demand to support other processors (like ARM or STM)  but would be happy to help integrate if required for a project. 

## Pilots

Pilots are still at an early stage, the first tests in February, as expected, highlighted problems, and I just did a circuit around SE Asia visiting a number of potential partners. The next three trials are likely to be … 

**Magi Farm \-** An innovative BSF (Black Soldier Fly) facility in Indonesia. They have two upgraded sensors, and a controller to monitor and control climate in their breeding and nursery spaces. Looking forward to seeing results over the next month or so. 

**Graam Disha** \- Are in the process of funding and building a Proof of Concept \- the idea is to capture temperature and humidity from small-holder farmers and deliver actionable insights through an App that they are already working with for market access. Long term, the intention is to use Machine Learning to predict pest outbreaks, enabling application of organic solutions and the reduced use of chemical pesticides. 

**Unnamed \-**  A manufacturer of recycling machinery is looking to add weighing functionality to its impact-focused machines as a first step in allowing remote monitoring.  More details next quarter. 

## Support needed

So far this project has been mostly my own work, and funding \- though i have had help and technical support from a number of people.  

It would be great to find some other developers, either to work on the platform itself, or to build projects with Frugal-IoT and identify bugs and problems in the process.  Everything is open-source, and there will not now, nor will there be, a cost to use it, copy it, or build on it. 

Some financial support would be great, I’m spending a fair bit on samples of boards and sensors, and on travel to meet with potential partners.  Natural Innovation.org is a US 501c3 (non-profit) that can accept donations. 