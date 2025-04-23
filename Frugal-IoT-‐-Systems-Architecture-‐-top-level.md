The basic architecture consists of:

* Affordable sensor nodes based on off-the-shelf boards and sensor components.
* Optional Local hub so the system can operate when the net is down.
* WiFi, LoRa or cellular connection to the internet.
* MQTT Broker that can relay large volumes of messages
* MQTT Logger that can selectively store data for later analysis
* HTTP Server providing access to the Broker (current) and Logger (past) data
* HTML / CSS / Javascript User interface that can be viewed on Phone or Desktop browsers.

![Frugal Iot - architecture - high level](https://github.com/user-attachments/assets/279644d5-edb3-48cc-af66-c8845678a158)

#### Nodes

Typically either:
a: an off the shelf development with off the shelf sensors attached in an ABC box. 
b: A reprogrammed device - currently supporting Sonoff switches and Lilygo Higrow plant sensors

More on Wiki: "[Frugal IoT - nodes](https://github.com/mitra42/frugal-iot/wiki/Frugal-IoT-%E2%80%90-Nodes)" 


#### Optional local hub

The concept is to support data connections locally, and allow a group of nodes to work better if the internet is intermittent. 

No work has been done on it as of April 2025.

#### Communications

A variety of means of nodes communicating with the net are being explored, currently only WiFi is supported, with LoRaWan and Cellular/GSM requiring more development. 

See Google Doc:"[Frugal IoT - Communications Architecture](https://docs.google.com/document/d/1wDgM1iaDhdXgV7b9FA1oksiGzazXhUDrUy1J63-ZeIM)"

#### MQTT Broker 

Using an off the shelf package "Mosquito", with trivial configuration, and running on our server at naturalinnovation.org.

This is easy to change if anyone wants to run their own infrastructure. 

#### MQTT Logger

A separate and efficient package that just logs MQTT messages to files, allowing back data to be analysed in the client or elsewhere.

Its on [github:mitra42/frugal-iot-logger](https://github.com/mitra42/frugal-iot-logger) and works well on laptops for example to collect any kind of MQTT data. 

#### HTTP Server

A simple server, that can deliver up the User Interface. It can also host, or work independently with, the MQTT Logger. 

There is an instance on naturalinnovation.org.

The code is on [github:mitra42/frugal-iot-server](https://github.com/mitra42/frugal-iot-server) and also works well on laptops for development. 

#### 
