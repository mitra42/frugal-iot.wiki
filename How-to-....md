# Frugal IoT - How To ...

This is a top-level document on how to do various things - a bit like a FAQ.  

Absence of a link typically means the necessary document has not been written yet.

## Index (including pointers to other documents) 

#### Build a ...
  * [Air Quality Sensor](https://github.com/mitra42/frugal-iot/wiki/Build-an-Air-Quality-sensor)
  * [Temperature and Humidity Sensor](https://github.com/mitra42/frugal-iot/wiki/Building-a-temperature---humidity-sensor)
  * [Weight sensor / Scales](https://github.com/mitra42/frugal-iot/wiki/Building-a-weight-sensor)
  * [WiFi relay - programming a Sonoff](https://github.com/mitra42/frugal-iot/wiki/Programming-a-Sonoff)
  * [Flashing any project to a device](https://github.com/mitra42/frugal-iot/wiki/Programming-and-configuring-a-device-on-PlatformIO-or-ArduinoIDE)

#### [Configuring almost anything](https://github.com/mitra42/frugal-iot/wiki/Configuration)

#### Develop on devices
  * Selecting hardware: [list of supported hardware](https://github.com/mitra42/frugal-iot/wiki/Supported-Hardware)
  * Developing a new project or example using exiting sensors, actuators, and controls
  * [Get setup for development](https://github.com/mitra42/frugal-iot/wiki/Development-%E2%80%90-getting-setup#developing-on-the-server-logger-and-client) - anything more than flashing a device
  * [Adding a new sensor](https://github.com/mitra42/frugal-iot/wiki/Including-support-for-a-new-sensor) - any kind of input
  * Add a new actuator - any kind of output e.g. a display, or a relay
  * Control - something that: Reads from other components (on its own, or other devices); makes decisions; and writes back.
  * System components - talk to Mitra, or open a Github issue as this gets complicated
  * Developing on the core library

#### Develop on the cloud**
  * Developing on the UX
  * [Developing on the Server or Logger](https://github.com/mitra42/frugal-iot/wiki/Development-%E2%80%90-getting-setup#developing-on-the-server-logger-and-client)

#### More esoteric for developers
  * [How to find or refer to one element of the system from others](https://github.com/mitra42/frugal-iot/wiki/Moving-Server,-Broker,-Client,-Logger,-Node-independently-%E2%80%90-how-they-find-each-other)

#### Administer the system**
 * [Add an organization](https://github.com/mitra42/frugal-iot/wiki/How-to-...#how-to-add-an-organization)
 * [Add a project](https://github.com/mitra42/frugal-iot/wiki/How-to-...#adding-a-project)
 * [Move device from one project to another](https://github.com/mitra42/frugal-iot/wiki/How-to-...#moving-a-device-to-a-new-project)

## Longer answers - linked from above

#### How to add an organization

** Note this may be out of date, and almost certainly requires admin priviliges you don't have ! **

Each group using Frugal IoT should have an `organization`
- `organizations` will be used for controlling permissions etc
- The organization's abbreviation is the first part of `topics`

To add an Organization: Select
* A short abbreviation - one word, all lower case e.g. "abc"
* A password - typical password rules, no spaces e/.g. "mysecret!1234"
  * (at the moment this isn't very secret, we'll fix this as part of [issue#89](https://github.com/mitra42/frugal-iot/issues/89)
  
* On `frugaliot.naturalinnovation.org` (currently only mitra can do this - create an issue):
  * `mosquitto_passwd -b /etc/mosquitto/mosquitto_passwords` `abc` `mysecret!1234`
    * its unclear if permissions on this file should be `-rwx------ mosquitto mosquitto`, or be owned by root as message says
  * `service mosquitto restart`   # This might not be necessary, its unclear

* Create a configuration file in [frugal-iot-server/config.d/organizations](https://github.com/mitra42/frugal-iot-server/tree/main/config.d/organizations)
  * use the existing dev.yaml as a template
  * In future: The config.d file will be removed from the git because it may contain private passwords for the mqtt broker so for now if using `frugaliot.naturalinnovation.org` this means contacting Mitra to get it posted to the server. 

* Edit the code for the nodes. 
  * Make sure your `main.cpp` sets the correct organization. e.g. 
    * As first thing under the `include`s 
      * `System_Frugal frugal_iot("abc", "developers", "SHT30", "SHT30 Temperature and Humidity Sensor");` 
        * Note the project name in the code is usually `developers` and then later configured on devices on deployment      
    * and in main.cpp:setup
      * `frugal_iot.configure_mqtt("frugaliot.naturalinnovation.org", "abc", "notverysecret");
        * (in future this information will come from the `data` directory so that it is not made public in git) 

Note: A longer name, and a description are likely to be required for organizations in future.

* Add permissions for this organization
  * At least .... add `1 ADMIN abc` and `0 READ abc` or `1 READ abc` (for some TBD reason it wont allow login if just admin permissions)
    * At the moment (and it needs fixing) I can only do this offline by downloading the frugal-iot.db using sql to add then ...
    * service frugaliot stop; sftp frugal-iot.db; service frugaliot start; // order is important as server will write the db while stopping 
  * Edit permissions using dashboard/admin.html to add org's admins

* Add OTA directory: `frugal-iot-server/ota/abc`


#### Adding a project

** Last updated Feb 2026.**
** Almost certainly requires admin priviliges you don't have! **

This needs adding to the config file for the organization in `config.d`, this controls what gets logged about the project and also makes sure that the
project shows up in the dropdown on `index.html`

The config.d file doesn't appear in the git because it may contain private passwords for the mqtt broker so
- for now if using `frugaliot.naturalinnovation.org` this means contacting Mitra to get it posted to the server. 

#### Moving a device to a new project

If you have physical access follow the following steps - in order! 
* Access the device's captive portal - connect to it its WiFi
* Change the project, make sure to get the new name EXACTLY right, it will be lower case and is the id, NOT the name of the project (e.g. "lotus" not "Lotus Ponds"
* Restart the device - which you can do from the captive portal. 
* Check anything that might be wired to this device - controls etc, they will need updating in the UX. 

Note this is currently (Feb2026) being worked on to make it possible to do without physical access to the device, see [issue#205](https://github.com/mitra42/frugal-iot/issues/205)
