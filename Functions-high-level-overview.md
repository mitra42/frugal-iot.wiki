
# Frugal IoT - functions high level

## At a High Level

This is a high level view of the functions that occur on lots of classes of Frugal IoT. Its intentionally a summary that glosses over the details. 

There are three core things (and lots of minor things) to get an understanding of

* Main Sequence - the order that sets up a node, and then loops
* Subclassing Sensor and Actuator modules and their related INputs and OUTputs
* Messaging


_In the notes below:_
_S, A, or C. : for a **S**ensor, **A**ctuator or **C**ontrol_
_INxxx or OUTxxx : for any of the **IN**puts or **OUT**puts e.g. An INuint16 INbool OUTfloat etc_


#### Main sequence

The main sequence consists of .

* setup()
  * pre_setup
  * user defined adding of modules
  * setup on each module
* loop()
  * periodic - run when a global timer expires (typically 10s when powered, or maybe 10mins on batteries)
  * infrequent - in each module, checks module-specific timer to see if it runs. (e.g. an hour)
  * loop - runs every time around this loop (e.g. 10ms) 

The key concept to understand is that each step cycles through every module where there may be generic, or subclassed functionality. And most modules cycle through their INputs and OUTputs for message related functions.

This main sequence is expanded below 

#### Modules and INputs/OUTputs.

There are four kinds of modules

* **S**ensors: Measure something like temperature, or humidity.  They have **OUT**puts to which the results are sent
* **A**ctuators: Perform an action that results in a change - e.g. turn on a LED or a relay.  They have **IN**puts used to control them.
* **C**ontrols: Perform calculations, and make decisions. They have **IN**puts and **OUT**puts.
* **S**ystem: Everything else - for example, messaging, time, discovery & wifi are all System modules.

*IN**puts and **OUT**puts come in flavors depending on the type of value e.g. INbool receives boolean inputs, while OUTfloat sends float outputs.   Current types supported are: bool, uint, float, color, text.  INputs can be `wired` to other modules either on the same or different nodes, and OUTputs can be `wired` from other modules

Adding new sensors for example, consists of defining a new sensor subclass, and defining the methods that are different for this sensor (typically initializing, reading and validating). The functions to subclass are detailed below. 

#### Messages

Messaging is how everything hooks together, (almost) all communications between modules, nodes, and UX is done via messages, which can move locally on a node, or get sent to another node via MQTT over WiFi; LoRa; or directly using mDNS.

#### Other concepts to be aware of
See [Concepts](https://github.com/mitra42/frugal-iot/wiki/Concepts)


## Main Sequence Structure and Order

Expanding the main sequence, in particular to understand the order. 

Note that many functions are run on each module. The order they are run is Actuators; Sensors, Controls, Buttons, System; and within each group is defined by the order things are added in main.cpp or system/frugaliot.cpp.

In particular System modules are in the order: FS, Messages, WiFi, Power, Discovery, Watchdog, OTA, Lora, Captive, MQTT.

In the code below, this is abbreviated as `Group::setup` meaning running through each module running `setup()`.

* `main::setup`
  * `frugal_iot::pre_setup`
    * `powercontroller->checkLevel` - if battery is low, immediate long deep sleep
    * `startSerial` - start debug
    * `fs_LittleFS->pre_setup()` - start file system
    * `powercontroller->pre_setup()` - global power on e.g. on Lilygo
    * `readConfigFromFS` - just for frugal-iot module - this gets `project` which is used by other functions.
  * _configure mqtt & power & buttons & Loramesher & OLED_
  * _configure app specific things - sensors, actuators & controls_
  * `frugal_iot::setup`
    * Group::`setup` - runs for each group
      * Module::`setup` - each module should, where appropriate  
        * `readConfigFromFS`
        * power up and initialize sensor
    * `OTA::setup_after_mqtt_setup`. 

* wifi state machine when setting status to `WL_CONNECTED`
  * `frugal_iot::setup_after_wifi`
    * {time,mqtt,ota}.`setup_after_wifi`

* mqtt when it connects
  * `frugal_iot::setup_after_mqtt`
    * _loramesher gateway role_

The main loop is split into three concepts - `loop` which runs frequently, `periodic` running once per period (which if sleeping is once between sleeps), and 'infrequent` which is based on a timer, and could be more or less often than `periodic` 
* main::loop
  * - only run if `periodic` timer expired
    * _app specific code_
  * `frugal_iot.loop`
    * - only run if `periodic` timer expired
      * `periodically`
        * Group::`periodically` - functions like reading sensors that happen once each period
      * `infrequently`
        * Group::`infrequently` - functions that keep track of their own time e.g. OTA runs every hour. 
    * Group::`loop` - functions that happen very frequently, e.g. MQTT or WiFi state machines. 
    * `maybe_sleep` - deciding if it will sleep, and if so preparing for it
      * `prepare`
        * Group::`prepare` - each sensor turns off its power
      * `sleep`
      * `recover` (note this is only for Light Sleep modes, Deep sleep starts setup again).
        * Group::`recover` - each sensor turns on its power

#### Sleep

In Light sleep, `prepare` turns things off, including power to the sensor, then `recover` undoes this. This should, but is not yet be pushed out to modules via Grouo::`prepare`

Deep Sleep changes things a litle as the `sleep` call never returns. It runs main::setup again, and System_Power::setup in the case of Deep Sleep calls recover

## Functions subclassed on Modules

Each sensor or actuator subclasses a class that does a lot of the work for the default case. e.g. Sensor_SHT subclasses a generic Sensor_HT that deals with functions common to most types of Humidity & Temperature sensors. 

For example an Actuator might subclass act() to read the input and set a digital or analog pin. 

Or a Sensor would subclass setup to initialize the sensor, and either readValidateConvertSet or any of the parts (e.g. `read`) to read the sensor. 

See also [Including support for a new sensor](https://github.com/mitra42/frugal-iot/wiki/Including-support-for-a-new-sensor) for a breakdown of Sensor functions.

TODO write equivalent for Actuators & Controls

