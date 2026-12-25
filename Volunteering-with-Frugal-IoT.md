# Volunteering with Frugal IoT

There are lots of ways to get involved with Frugal IoT, and the right one depends on how much time you have, what skills you bring, and what you care about. Below are a few options, from building a single device for your own use, to working on the core system.

Whichever you choose, start with [Getting Started](https://github.com/mitra42/frugal-iot/wiki/Getting-Started): flash an example onto a board, connect it to WiFi, and see it on the dashboard. It only takes a short while, and it gives you a feel for how the parts fit together. And ... if you run into problems, tell us, as feedback on documentation and procedures is one of the most useful things you can do. 

### Build something you need

The simplest, and often most useful, way to help is to pick a problem you really want to solve, ideally in your own region and on a topic you care about. It might be a farm, a garden, a water tank, or a building. Build it using the [How To](https://github.com/mitra42/frugal-iot/wiki/How-to-...) pages, and tell us what gave you trouble - what was hard, what broke, or what was missing. We can then work with you to fix it.

This matters more than it might seem. Every problem you hit is one the next person would have hit too, so each fix makes Frugal IoT easier for everyone who follows. If you like, write up what you built as a wiki page, so others can build it too.

### Join one of the big projects

If you would rather be part of a larger effort, there are several projects underway that need help with building, testing and deploying.

#### Weather station

We are designing an affordable weather station, making conscious trade-offs between reliability, functionality, affordability and accuracy, rather than pretending we can have all four (see [Tradeoffs](https://github.com/mitra42/frugal-iot-weather/wiki/Tradeoffs)). The [weather wiki](https://github.com/mitra42/frugal-iot-weather/wiki) covers the options for sensors (wind, rain, light and more), power and enclosures, and the code is in [`frugal-iot-weather`](https://github.com/mitra42/frugal-iot-weather). 

This project is moving fairly fast, currently we are buying and testing various cheap hardware, 
so best would be to take a look through the Wiki, and then introduce yourself in the [Frugal Weather](https://chat.whatsapp.com/Kdy9ZvCH1zi2Q7qTNQMAMl?mode=gi_t) Whatsapp group. 

For a really challenging problem - figuring out an affordable way to do Ultrasonic wind speed and direction would be great, or radar based rain detection. Either of these would improve reliability substantially over moving-part solutions, but current off-the-shelf components appear to be too expensive. 

This project is going to need a lot of [integrations](https://github.com/mitra42/frugal-iot-weather/wiki/Integration)- into existing devices - into prediction software - into weather services like Weather Underground etc. These are discrete tasks that will each be useful. 
#### Automated irrigation

[`frugal-iot-irrigation`](https://github.com/mitra42/frugal-iot-irrigation) automates irrigation in a (presumed) solar environment. It controls irrigation across multiple sectors, on a fixed schedule or based on soil moisture, and can hold off when the tank is low or power is short.  It has applications in places where managing often scarce water is important, and budgets are low. 

On appropriate hardware, it can also include an optional MPPT tracker for solar charging.

A custom I2C MOSFET board for switching 8 valves, has been manufactured but not yet tested, so we need people to build, test and deploy it. 

There have been request to support "[crop profiles](https://www.fao.org/4/s2022e/s2022e00.htm)" (better link needed) to use measurement of temperature, humidity, soil moisture, to determine irrigation requirements. Figuring out a plan to expand on the POC currently in frugal-iot-irrigation would be an interesting and useful challenge for someone. 

#### Ultrasonics for Alternate Wetting and Drying (AWD) in rice

Kopernik - a social innovation lab in Indonesia - has a project to help rice farmers switch to "[Alternate Wetting and Drying](https://www.iwmi.org/news/explainer-alternate-wetting-and-drying-irrigation-technique/)". One way to increase uptake is to reduce the farmer's burden of going out to the field each day to check the water table height by peering into a sunken tube.

Kopernik wants to introduce an ultrasonic water sensor to do this. [`kopernik-ultrasonic`](https://github.com/mitra42/kopernik-ultrasonic) is an ultrasonic water level sensor. It could be built on any dev board, but we are focused on [our own LoRa board](https://github.com/mitra42/frugal-iot-hw-lora) because the sensors are likely to be widely spread, and out of range of WiFi. 

We have a prototype, and did some early testing, but Kopernik's next stage is to figure out a suitable enclosure - combining affordability with protection - and to field test it and then pilot test. 

There will need to be an integration process, to use the information from the sensors to drive alerts, both to water the fields, and also when sensors aren't functioning. 
#### Agriculture sensor

The [agriculture sensor](https://github.com/mitra42/frugal-iot/wiki/Building-an-agriculture-sensor) measures soil moisture and temperature, and air temperature and humidity. What it needs now is people to build it, deploy it, test it with real smallholder farmers, and report back on what works and what doesn't. It runs on an ESP32-C3 SuperMini or on the Frugal-IoT sensor board ([`frugal-iot-hw-sensor`](https://github.com/mitra42/frugal-iot-hw-sensor)), and the code is in [`examples/agri`](https://github.com/mitra42/frugal-iot/tree/main/examples/agri).

### Go deeper into the system

If you are comfortable with code, or want to be, there is plenty to do on Frugal IoT itself. See [Development - getting setup](https://github.com/mitra42/frugal-iot/wiki/Development-%E2%80%90-getting-setup) to get your environment ready.

Some areas to potentially get involved include.... 
#### Add a sensor

Every new sensor Frugal IoT supports opens it up to new uses. [Including support for a new sensor](https://github.com/mitra42/frugal-iot/wiki/Including-support-for-a-new-sensor) walks through how to add one.

Some targets include: 
* Adding multi-way buttons, to then be combined with an OLED or LCD into practical control units.
* Particulate sensors - a variety exist, but interfacing is something we haven't figured out yet. 
* Cameras - there are lots of cheap tiny cameras out there, and we've bought a number of them, but have not yet had time to test them, build drivers, and then figure out the best way to integrate into Frugal-IoT. Would love to collaborate with someone on this, to enable for example Camera Traps. 

#### Communications - GSM
Frugal-IoT supports a range of communication technologies - WiFi, LoRa, ESPnow, mDNS. It also (relatively) seemlessly bridges messages across multiple technologies - e.g. WiFi nodes to LoRa mesh to WiFi to the net. Currently it doesn't support GSM and this would be an interesting task for someone. 

#### Actuators - self powered 12V relay

The Sonoff R4 makes for a superb control device, switching 110-240 Volts safely, with a built in power supply.  A similar device is needed for 12V, simple as possible - 12V in, 12V out, with a WiFi enabled switch in the middle, all in an affordable enclosure (like 40mm poly pipe)
#### Pick up an issue

TODO: point at some long-standing issues and re-assess "good first issues" and "help wanted"?

The [good first issues](https://github.com/mitra42/frugal-iot/issues?q=is%3Aopen+label%3A%22good+first+issue%22) are a gentle way in, and [help wanted](https://github.com/mitra42/frugal-iot/issues?q=is%3Aopen+label%3A%22help+wanted%22) marks places we would particularly value help. Other labels, such as `hardware`, `sensors` and `C++ expert`, let you find issues that match your skills.


#### Data and AI

The data from sensors becomes much more useful when it can be used to make predictions, for example of pest outbreaks or hyper-local weather. [Using AI with Frugal IoT](https://github.com/mitra42/frugal-iot/wiki/Using-AI-with-Frugal-IoT) shows how to ask an AI assistant about your readings today; we would love help building a framework that makes predictions from the data.

#### Other parts of the system

The node firmware is only one part. The dashboard is in [`frugal-iot-client`](https://github.com/mitra42/frugal-iot-client), the server in [`frugal-iot-server`](https://github.com/mitra42/frugal-iot-server), and the logger in [`frugal-iot-logger`](https://github.com/mitra42/frugal-iot-logger), and each has its own issues.

### Other ways to help

Not everything needs code or a soldering iron.

- **Documentation** - if something on the wiki confused you, it will confuse others too. Fixing it is a real help.
- **Testing** - we can't test on every board. If you have hardware we don't, try the issues labelled [`test_on_node`](https://github.com/mitra42/frugal-iot/issues?q=is%3Aopen+label%3Atest_on_node).
- **AI/ML or mechanical engineering** - see [Collaborating](https://github.com/mitra42/frugal-iot/wiki/Collaborating-with-Frugal-IoT).

### Getting in touch

The best way to reach us is the [WhatsApp community](https://chat.whatsapp.com/IbAD93DXtmZGLdGtKWPro2), where you can ask questions and tell us what you are working on. 

For specific bugs or feature requests, open a [GitHub issue](https://github.com/mitra42/frugal-iot/issues). From our perspective, documentation that is hard to understand is a `bug` deserving of an issue (or a fix if you figure it out). 
