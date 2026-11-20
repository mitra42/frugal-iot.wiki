# Frugal IoT - How To ...

This is a top-level document on how to do various things - a bit like a FAQ.  

Absence of a link typically means the necessary document has not been written yet.
## Index (including pointers to other documents) 

#### Build a ...
  * [Air Quality Sensor](https://github.com/mitra42/frugal-iot/wiki/Build-an-Air-Quality-sensor)
  * [Temperature and Humidity Sensor](https://github.com/mitra42/frugal-iot/wiki/Building-a-temperature---humidity-sensor)
  * [Weight sensor / Scales](https://github.com/mitra42/frugal-iot/wiki/Building-a-weight-sensor)
  * [WiFi relay - programming a Sonoff](https://github.com/mitra42/frugal-iot/wiki/Programming-a-Sonoff)
  * [Flashing any project to a device - Getting Started](https://github.com/mitra42/frugal-iot/wiki/Getting-Started)
  * [Remote LCD display](https://github.com/mitra42/frugal-iot/wiki/Building-a-remote-LCD-display)
  * [Solar power agriculture sensor - temperature, humidity, soil temperature and moisture.](https://github.com/mitra42/frugal-iot/wiki/Building-an-agriculture-sensor)
  * [Solar powered power bank for a device](https://github.com/mitra42/frugal-iot/wiki/Power-design)

#### [Configuring almost anything](https://github.com/mitra42/frugal-iot/wiki/Configuration)

#### [Ask AI about your readings](https://github.com/mitra42/frugal-iot/wiki/Using-AI-with-Frugal-IoT)

#### Develop on devices
  * Selecting hardware: [list of supported hardware](https://github.com/mitra42/frugal-iot/wiki/Supported-Hardware)
  * [Start your own project from an example](https://github.com/mitra42/frugal-iot/wiki/Development-%E2%80%90-getting-setup#developing-a-node-or-the-library) - using existing sensors, actuators, and controls
  * [Get setup for development](https://github.com/mitra42/frugal-iot/wiki/Development-%E2%80%90-getting-setup) - anything more than flashing a device
  * [Adding a new sensor](https://github.com/mitra42/frugal-iot/wiki/Including-support-for-a-new-sensor) - any kind of input
  * Add a new actuator - any kind of output e.g. a display, or a relay
  * Control - something that: Reads from other components (on its own, or other devices); makes decisions; and writes back.
  * System components - talk to Mitra, or open a Github issue as this gets complicated
  * [Developing on the core library](https://github.com/mitra42/frugal-iot/wiki/Development-%E2%80%90-getting-setup#working-on-the-library-too)

#### Develop on the cloud
  * [Developing on the UX (client)](https://github.com/mitra42/frugal-iot/wiki/Development-%E2%80%90-getting-setup#developing-on-the-client)
  * [Developing on the Server or Logger](https://github.com/mitra42/frugal-iot/wiki/Development-%E2%80%90-getting-setup#developing-on-the-server-logger-and-client)

#### More esoteric for developers
  * [How to find or refer to one element of the system from others](https://github.com/mitra42/frugal-iot/wiki/Moving-Server,-Broker,-Client,-Logger,-Node-independently-%E2%80%90-how-they-find-each-other)

#### Administer the system
 * [Add an organization](#how-to-add-an-organization)
 * [Add a project](https://github.com/mitra42/frugal-iot/wiki/How-to-...#adding-a-project)
 * [Move device from one project to another](https://github.com/mitra42/frugal-iot/wiki/How-to-...#moving-a-device-to-a-new-project)

## Longer answers - linked from above

#### How to add an organization

There is a script to do this, has to be run by someone with shell access to the server.

Usage: scripts/addorganization.zsh <org-id> <org-name> <email> <phone> <password>
Example: scripts/addorganization.zsh abc "Clever People" foo@abc.org +61123456 "secret!123"

#### Adding a project

Navigate to the "Admin" tab of the Dashboard (if you do not see this, it is because you do not have Admin priviliges for any Organization).

You should see a (possibly empty) list of projects for the organization.  

Enter a short, all lower case, no spaces, name for the project (latin alphabet only), and a longer mixed case with spaces name and click "Add"

#### Moving a device to a new project

While you could just change the defines and reflash the device, this will leave some inconsistent messages on the server. 

If you have admin privileges, you can click on the Nodes tab, to see a list of nodes, the project id is actually a drop-down.  
