
# Frugal IoT - functions high level

This is a high level view of the functions that occur on lots of classes of Frugal IoT. Its intentionally a summary that glosses over the details. 


Abbreviations | Means
--------------|-------
S, A, or C.   | An Actuator, Sensor or Control
INxxx or OUTxxx | An INuint16 INbool INcolor etc

#### Incoming to Actuators

Function |  |
---------|---------|
mqtt.dispatch(path, payload)|if isSet calls Actuator.dispatchTwigAll
A.dispatchTwigAll(twig,payload,isSet)|calls all A.dispatchTwig 
A.dispatchTwig(id, leaf, payload, isSet=true)| Calls each INxxx.dispatchLeaf then A.act if any change
A.act()| Reads from INxxx.value etc and takes action (such as changing outputs)

#### Incoming to Sensors - 

As for Actuators:

mqtt.dispatch => (if isSet) Sensor.dispatchTwigAll -> s.dispatchTwig -> OUTxxx.dispatchLeaf but doesnt call act

See also [Including support for a new sensor](https://github.com/mitra42/frugal-iot/wiki/Including-support-for-a-new-sensor) for a breakdown of Sensor functions.

#### Outgoing sensor readings

Function |  |
---------|---------|
Loop (or periodically)|readAndSet
S.readAndSet|reads physical sensor, calls S.set or OUTxxx.set directly
S.set(...)|calls OUTxxx.set
OUTxxx.set|If changed calls Mqtt.messageSend and sendWired
OUTxxx.sendWired|calls Mqtt.messageSend

#### Incoming to Control
Function |  |
---------|---------|
mqtt.dispatch(path, payload)|calls Control.dispatchTwigAll and Control.dispatchPathAll
C.dispatchTwigAll|calls each INxxx & OUTxxx.dispatchLeaf then if changed C.act()
C.act()|Makes state changes, the result of one or more messages being received, may call OUTxxx.set
OUTxxx.set| see Outgoing sensor readings


### Structure and Order

This section is decoding the code to draw out the order things run.

Many functions are run on each module. The order, defined by the order things are added is
Actuators; Sensors, Controls, Buttons, System
  and System is in the order: FS, Messages, WiFi, Power, Discovery, Watchdog, OTA, Lora, Captive, MQTT, 
in the code below, this e.g `Group::setup`

* main::setup
  * `frugal_iot::pre_setup`
    * `powercontroller->checkLevel` - if battery is low, immediate long sleep
    * `startSerial` - start debug
    * `fs_LittleFS->pre_setup()` - start file system
    * `powercontroller->pre_setup()` - global power on e.g. on Lilygo
    * _set `project` from FS - has to be super early_
    * `readConfigFromFS` - just for frugal-iot module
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

Loops are split into three concepts - `loop` which runs frequently, `periodic` running once per period (which if sleeping is once between sleeps), and 'infrequent` which is based on a timer, and could be more or less often than `periodic` 
* main::loop
  * - only run if `periodic` timer expired
    * _app specific code_
  * `frugal_iot.loop`
    * - only run if `periodic` timer expired
      * `periodically`
        * Each Group::`periodically`
      * `infrequently`
        * Each Group::`infrequently`
    * Group::`loop`
    * `maybe_sleep`
      * `prepare`
        * Group::`prepare`
          * each sensor.`prepare` - turns off power
      * `sleep`
      * `recover`
        * Group::`recover`
          * each sensor.`recover` - turns on power

#### Sleep

In Light sleep, `prepare` turns things off, including power to the sensor, then `recover` undoes this. This should, but is not yet be pushed out to modules via Grouo::`prepare`

Deep Sleep changes things a liitle as the `sleep` call never returns. It runs main::setup again, and System_Power::setup in the case of Deep Sleep calls recover

#### Example from SHT sensor
*constructor
 * start I2C 
 * create device from device library
* setup
  * `powerUp` - turn on power
  * `Sensor_HT::setup` = `Sensor::setup`
    * `readCongigFromFS`
  * `sht->begin` - start sensor
  * `sht->requestData` - dummy request as first reading usually wrong
* periodically = `Sensor::periodically`
  * readValidateConvertSet
    * ...
    * sht->requestData();

