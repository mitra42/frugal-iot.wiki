# Welcome to the frugal-iot wiki!

<img width="192" height="192" alt="icon-192x192" align="right" src="https://github.com/user-attachments/assets/18caa911-42b1-4592-b4d9-192765f40c7d" />

Documentation is gradually being moved here from the [Google Drive](https://drive.google.com/drive/folders/1VRrBSEATjN9i-Fx3X48nKeh_lJCg1sto)

## High level documentation - read these first 
* [A theory of change](https://github.com/mitra42/frugal-iot/wiki/A-theory-of-change)
* [Systems Architecture](https://github.com/mitra42/frugal-iot/wiki/Systems-Architecture-%E2%80%90-top-level)
  * Including pointers to the github repos for each component. 
* [Nodes](https://github.com/mitra42/frugal-iot/wiki/Nodes) - how the sensor nodes work and the different parts of their design.
* [Supported Hardware](https://github.com/mitra42/frugal-iot/wiki/Supported-Hardware) - understand what is currently supported.
* [High level view of simple scenarios](https://github.com/mitra42/frugal-iot/wiki/High-level-view-of-simple-scenarios)
* Updates - all the [News](https://github.com/mitra42/frugal-iot/wiki/News) as it happens.
* [Collaborating](https://github.com/mitra42/frugal-iot/wiki/Collaborating-with-Frugal-IoT)

## Are you ... device user/builder, device developer, Frugal-IoT developer

### Device User - for people who want to use or build something developed by others.

See [How To](https://github.com/mitra42/frugal-iot/wiki/How-to-...#build-a-) for how to flash a specific project e.g.:
[Air Quality Sensor](https://github.com/mitra42/frugal-iot/wiki/Build-an-Air-Quality-sensor); 
[Temperature and Humidity Sensor](https://github.com/mitra42/frugal-iot/wiki/Building-a-temperature---humidity-sensor);
[Weight sensor / Scales](https://github.com/mitra42/frugal-iot/wiki/Building-a-weight-sensor);
[Agriculture sensor](https://github.com/mitra42/frugal-iot/wiki/Building-an-agriculture-sensor)
or an off-the-shelf device like a Sonoff.

* [Programming and configuring a device on PlatformIO or ArduinoIDE](https://github.com/mitra42/frugal-iot/wiki/Programming-and-configuring-a-device-on-PlatformIO-or-ArduinoIDE)

### Device Developer - you want to add a sensor, or an actuator or build a custom device

See [How To](https://github.com/mitra42/frugal-iot/wiki/How-to-...#develop-on-devices) for how to get setup as a developer, or work on different parts of the system - for example to add a new sensor. 

* [Including support for a new sensor](https://github.com/mitra42/frugal-iot/wiki/Including-support-for-a-new-sensor)

The guide for [Ardunino IDE](https://github.com/mitra42/frugal-iot/wiki/Development-%E2%80%90-Arduino-IDE-hints) may be useful, if you don't have access to the recommended PlatformIO.

### Frugal-IoT Developer - you want to contribute to the project at a core level

See [How To](https://github.com/mitra42/frugal-iot/wiki/How-to-...#develop-on-devices) for how to get setup as a developer, or work on different parts of the system - for example to add a new sensor. 

And [Debugging](https://github.com/mitra42/frugal-iot/wiki/Debugging)

Then ... some deeper dives

* [Functions high level overview](https://github.com/mitra42/frugal-iot/wiki/Functions-high-level-overview)
* [Data flow and format](https://github.com/mitra42/frugal-iot/wiki/Data-flow-and-format)
* [How nodes/logger/server/broker/client find each other](https://github.com/mitra42/frugal-iot/wiki/Moving-Server,-Broker,-Client,-Logger,-Node-independently-%E2%80%90-how-they-find-each-other)
* [File structure for nodes](https://github.com/mitra42/frugal-iot/wiki/File-structure)
* [Power design](https://github.com/mitra42/frugal-iot/wiki/Power-design)
* [Power reduction](https://github.com/mitra42/frugal-iot/wiki/Power-reduction)
* [OTA - Over The Air updates](https://github.com/mitra42/frugal-iot/wiki/OTA-%E2%80%90-Over-The-Air-Update)
* [Configuration](https://github.com/mitra42/frugal-iot/wiki/Configuration)
* [Controls](https://github.com/mitra42/frugal-iot/wiki/Controls)




## Stories, articles, updates etc. 

* Google Drive: [Enabling low cost sensor networks](https://docs.google.com/document/d/1hOeTFgbbRpiKB_TN9R2a2KtBemCyeMDopw9q_b0-m2I) - the original white paper.
* Google Drive: [First batch of prototypes](https://docs.google.com/document/d/1kNnfi0J3IAN-lO_gQQv339tNrJpA-Tbus36ZT2CSPWk)
* Regular Updates: [December 2024](https://www.naturalinnovation.org/?id=3416); [March 2025](https://www.naturalinnovation.org/?id=3419); [September 2025](https://github.com/mitra42/frugal-iot/wiki/Frugal-IoT-Update-September-2025);
* Profiles of organizations and their needs 
* [Who else is doing interesting stuff relevant to Frugal IoT](https://docs.google.com/document/d/12s8VLSPirDKpUOIWLY2na792cmqfA4maqb0Wm8ItTmk)

## OBSOLETE DOCS THAT NEED UPDATING

TO be written or ported from Google Drive - some may be obsolete
* Other parts of the architecture - server; logger; local node etc
* Google Drive: [Technology Stack](https://docs.google.com/document/d/14FOHuUMZuHnf1PeE9sVBv15mh5fos6r5PXVZBBVu26o)
* Google Drive: [Comparison of different WiFi Dev boards](https://docs.google.com/document/d/1BBYlQzoJsdN-7Aoq3CWlZzeZnPgU0pUHzIIBZUQ8MP8)
* Frugal-IoT Repo: [docs/developer faq.md](https://github.com/mitra42/frugal-iot/blob/main/docs/developer%20faq.md)
* Frugal-IoT Repo: [docs/ota](https://github.com/mitra42/frugal-iot/blob/main/docs/ota.md)
* Google Drive: [Technology Stack](https://docs.google.com/document/d/14FOHuUMZuHnf1PeE9sVBv15mh5fos6r5PXVZBBVu26o)
* [How & where to add your own code](https://github.com/mitra42/frugal-iot/wiki/Including-your-own-code)
* [Pin usage for the D1 series](https://github.com/mitra42/frugal-iot/wiki/Pin-usage-for-D1-compatible-boards-and-shields)
* Google Drive: [Development plan for the Sensor Nodes](https://docs.google.com/document/d/1WYyJVIf0C_o3kLItPGr6FdfdUds3jvk-vCcCcStiPd0)
* [Functions high level overview](https://github.com/mitra42/frugal-iot/wiki/Functions-high-level-overview)
