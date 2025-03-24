# Frugal IoT - Systems Architecture - top level

The basic architecture consists of:

* Affordable sensor nodes based on off-the-shelf boards and sensor components.
* Optional Local hub so the system can operate when the net is down.
* WiFi, LoRa or cellular connection to the internet.
* MQTT Broker that can relay large volumes of messages
* MQTT Logger that can selectively store data for later analysis
* HTTP Server providing access to the Broker (current) and Logger (past) data
* HTML / CSS / Javascript User interface that can be viewed on Phone or Desktop browsers.

![Frugal Iot - architecture - high level](https://github.com/user-attachments/assets/279644d5-edb3-48cc-af66-c8845678a158)
