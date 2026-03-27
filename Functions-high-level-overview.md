
# DRAFT !! Frugal IoT - functions high level

This is a high level view of the functions that occur on lots of classes of Frugal IoT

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
  * frugal_iot::pre_setup
    * powercontroller->checkLevel() - if battery is low, immediate long sleep
    * startSerial - start debug
    * fs_LittleFS->pre_setup() - start file system
    * powercontroller->pre_setup() - global power on e.g. on Lilygo
    * _set "project" from FS - has to be super early_
    * readConfigFromFS - just for frugal-iot module
  * _configure mqtt & power & buttons & Loramesher & OLED_
  * _configure app specific things - sensors, actuators & controls_
  * frugal_iot::setup
    * Group::setup
    * OTA::setup_after_mqtt_setup

* wifi state machine when setting status to WL_CONNECTED
  * frugal_iot::setup_after_wifi
    * {time,mqtt,ota}.setup_after_wifi

* mqtt when it connects
  * frugal_iot::setup_after_mqtt
    * _loramesher gateway role_

* main::loop