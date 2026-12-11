# DRAFT
**THIS IS A WORK IN PROGRESS - MUCH MORE TO BE ADDED THOUGH WHAT IS HERE SHOULD BE ACCURATE**

# Frugal IoT Concepts

This document is intended to give a high level overview of some of the concepts in Frugal IoT for developers, so its a good place to start and there should be links to more detailed versions. 

Currently there is no particular order to these, I am just trying to bring documentation together on concepts that in many cases bridge nodes, logger/server and client. 

To be covered below: 

* System Architecture
* LoRa - how we'll handle longer range communications outside of WiFi range
* Back Data / Logging - how we keep track of, and serve, old data
* Interrupts
* Power
* [Local Ops - own server on RPi etc](#local-ops---own-server-on-rpi-etc)
* UX (both its ugliness and composability)
* [Captive Portal](#captive-portal)
* [Data Structures on the Client](#data-structures-on-the-client)
* [Internationalization and Multilingual](#multilingual)
* [Loops, periodic and infrequent](#loops-periodic-and-infrequent)
* [State retention - Node File System; MQTT broker, logger, RTC](#state-retention---node-file-system-mqtt-broker-logger-rtc)
* [Processors](#processors---including-adding-new-ones) - including adding new ones

And in other documents

* [Controls](https://github.com/mitra42/frugal-iot/wiki/Controls) a core building block, wiring inputs to outputs via standard, or custom algorithms.
* [Graphing](https://github.com/mitra42/frugal-iot/wiki/Graphing-%E2%80%90-how-it-is-implemented-and-used)
* [Messages - the core of Frugal IoT](https://github.com/mitra42/frugal-iot/wiki/Data-flow-and-format#message-passing)
* [Naming - how messages are addressed](https://github.com/mitra42/frugal-iot/wiki/Data-flow-and-format#message-structure)

### Multilingual 

Frugal-IoT is architected to be multi-lingual. 

Note that there are no strings created on the Node and translated on the Client, or vica-versa.

#### Nodes. 

On the node, the only text, that is human read, is in the Captive portal. 

The user can switch languages using the dropdown in that Captive Portal, and the preference is remembered on the node.

To use an internationalized string, instead of putting, for example: `F("Soil Moisture Tare")` into the code you would use `T->SoilMoistureTare`

Available strings are listed in`struct Texts` in `system/language.h`. To add a new string, add it at the bottom of `struct Texts` and to each set of translated strings in `system/language.cpp`. 

To add a new language, add it to `Language_t` in system/language.h and add a new table, following the same format, at the bottom of `system/language.cpp`

Typically new strings are obtained by asking an AI for "please give me the following strings in English, French, Spanish, German, Dutch, Bahasa Indonesia, and Hindi", so, there are bound to be mistakes - if you are a native speaker of any of the languages please feel free to edit and submit a PR. 

#### Client

The user chooses languages through a dropdown at the top-right of the Dashboard, and is passed in the URL. To remember the language bookmark the URL which looks something like `https://frugaliot.naturalinnovation.org/dashboard/?lang=EN` 

Strings used in `webcomponents.js` translated automatically if they appear in places that are listed in `i8ntags`. 

Note the `textContent` so `el('p',{},[ "Hello World" ])` will not get translated, but `el('p',{textContent: "Hello World"},[])` will be.

In other places, `getString("Hello World")` will also get the translated version.

To turn off translation for something that would otherwise be translated, add an attribute `i8n:false`. So for example `el('option', {value: "OTAUPDATE", textContent: "OTAUPDATE", selected: false, i8n: false})` will not be translated. 

To add strings, add to the bottom of each section of `languages` (Note, this may move to its own file at some point) 

To add a language, add a new table to `languages` and translate the English one. (Most AI's will translate the table in one go, while retaining the format.) 

#### Limitations

Strings used for messaging are not assumed to be read by humans (except when debugging) and so are not translated. So for example, there is no need for a French or Hindi version of `sht/temperature`

### Data structures on the client

The client keeps a tree of plain JavaScript objects that mirrors the MQTT topic hierarchy. 
It has no DOM, so the same tree drives the cards, a custom dashboard, or a test. All of it is in `core.js`.

```
MqttTopicProject     org/project                  one per project
  MqttTopicNode      org/project/node             one per device
    MqttTopicGroup   org/project/node/group       one per module, e.g. sht
      MqttTopic      org/project/node/group/leaf  one per value, e.g. sht/temperature
```

#### How it is built

* `mqtt-wrapper` fetches `/config.json`, then creates the `MqttTopicProject`.
* The project subscribes to `org/project`, where each node announces its id, and creates a `MqttTopicNode` for each new one.
* Each node subscribes to `org/project/node/#`.
* The first message for a group creates the group and all its topics from that module in `schema/modules.yaml`.
* A leaf not in the module comes from `schema/topics.yaml`, or is guessed from its suffix (e.g. `_setpoint`), otherwise it is logged as unrecognised.

#### What each holds

* `MqttTopic` - the current value (`state.value`), its history (`data`, used for graphing), and its schema fields (type, min, max, rw etc).
* `MqttTopicGroup` - its topics; and `summaryText()` for a one line summary of the module. A few modules (e.g. `relay`, `ota`, controls) have a subclass where a list of readings is the wrong shape.
* `MqttTopicNode` - its groups; and what a card shows: `status` (learned from how often it reports), `deviceConfig` (from `schema/devices.yaml`), `frontRows`, `summaryChips`.
* `MqttTopicProject` - its nodes.

#### Using it

* Derived values are getters on the tree - e.g. `mt.formatted`, `mt.usableName`, `mt.canWrite`, `mt.topicSetPath` - so a page reads them rather than walking the tree.
* Find a topic with `projectMt.findTopic(path)`; never construct a new `MqttTopic` for one that may already exist.
* Changes are announced as document events, e.g. `frugaliot:topicschanged` (a node or topic was added) and `frugaliot:groupchanged` (a value changed). 
* Elements are created by the page and bound with `el.mt = mt`. `mt.element` is usually null.
* `standaloneTopic(path)` builds a single topic for a widget embedded on a page with no tree.

See `CLAUDE.md` in `frugal-iot-client` for the full list of events and getters.

### Local Ops - own server on RPi etc

Frugal IoT does not need the internet. There are three ways to run it locally, which can be combined.

#### Standalone server on a Pi

* A Raspberry Pi (Pi 4 easiest, Pi Zero W works but is slow to install) runs the whole stack: Mosquitto, the server, the logger and the dashboard.
* Once installed it works offline - nodes talk to the Pi, and the dashboard is viewed from a phone or laptop on the same WiFi at `http://frugaliot.local:8080`.
* Nodes are pointed at it at build time with `SYSTEM_MQTT_HOST` and `SYSTEM_MQTT_ENROL_URL` (and the org, project and enrolment secret) in `platformio-secrets-local.ini`.
* Android phones generally cannot resolve `.local` names, so reserve an IP address for the Pi in the router and use that if in doubt.
* If the Pi cannot find a WiFi network it knows, it raises its own, `frugaliot-bridge-setup`, so it can be moved to a new site without a login.
* Limitations: no HTTPS, so no OTA updates; and the Pi has no battery-backed clock, so offline, logged data has the wrong time after a power cut.
* An OpenWrt router (64 bit, 512MB+, USB storage) can do the same job - see `docs/OPENWRT.md`.

See [Installing on a Raspberry Pi](https://github.com/mitra42/frugal-iot-server/blob/main/docs/INSTALLATION.md).

#### Pi as a bridge to a production server

* Mosquitto's bridge feature relays the Pi's topics to a production server, so the same nodes appear on both dashboards and can be controlled from either. The server, logger and nodes are unchanged.
* The Pi carries on by itself while the link is down.
* Readings taken during an outage are NOT forwarded - production timestamps on arrival, so a backlog would all claim the reconnect time. Production shows a gap instead.
* Controls (`set/` messages) are queued, so a change made on production takes effect when the Pi reconnects.
* An optional replica token lets the Pi pull the organization's logins and permissions from production every 15 minutes, so the same people can log in to the Pi.
* Setup: an ADMIN of the organization adds the bridge on production's dashboard (gear icon → Bridges), which gives a broker password and replica token; then `frugal-iot-addbridge-pi` on the Pi. `frugal-iot-diagnostic` reports whether it is connected.

#### mDNS directly between nodes

* With `-D SYSTEM_MDNS_WANT` (ESP32 only), nodes on the same LAN talk to each other directly, with no broker or server, even when the WiFi has no internet.
* Each node advertises `_frugaliot._udp` with its `nodeid` as its hostname, and periodically queries for others. Messages go between them as UDP datagrams, each acknowledged.
* A node subscribing to a topic on another node (e.g. a control wired to a sensor on another node) sends that node a `subscribe`, and the peer then sends each new value directly. Wildcards `+` and `#` work.
* A peer is not sent what it got over the WiFi itself, so nothing goes round in a loop.
* A peer with its own way out (say a LoRa node) can also be the uplink for nodes that have none.
* This runs alongside MQTT, LoRaMesher and ESP-NOW, not instead of them. See [Data flow and format](https://github.com/mitra42/frugal-iot/wiki/Data-flow-and-format) and the library's `docs/MESSAGE_ROUTING.md`.
* Code is in `system/mdns.cpp` in the `frugal-iot` library.

### Captive Portal

Every node runs a WiFi access point with a small web page for setting it up and checking it. It needs no internet, broker or app.

#### How to access it

* The AP is always on, not only when WiFi fails. It is open (no password).
* Its SSID is the node's name plus the hex part of its `nodeid`, e.g. `Common Ground 12bc34`. A name with no printable ASCII (e.g. all Hindi) falls back to the `nodeid`.
* Join it from a phone or laptop and the portal should open by itself. If not, browse to any `http://` address and you are redirected to it.
* A sleeping node's AP is off while it sleeps. It stays awake for 3 minutes after a reset (not a deep-sleep wake), and while someone on the AP has made a request in the last 2 minutes (`SYSTEM_CAPTIVE_STARTUP_MS`, `SYSTEM_CAPTIVE_ACTIVE_MS`).

#### What is on it

* A Restart button, and links to `/status` and `/status?full` - a plain-text dump of every value, for pasting into a message. `*` marks a value saved on the node.
* WiFi and MQTT connection status, and a dropdown of networks with a password field to join one.
* Language, then the node's project, name and description.
* Each module's lines - e.g. sensor readings, power `cycle` and `wake`, tare or calibrate, and setting the clock if `System_Time` is added.

#### How data gets on it

* A module adds itself by overriding `captiveLines()`, using `frugal_iot.captive->addString()`, `addNumber()`, `addBool()`, `addButton()`, or `valueSpan()` for a read-only value.
* `Sensor::captiveLines()` already shows each output, so most sensors need nothing.
* The page is built once, then values refresh in place by polling `/values/<moduleid>`. A module opts in with `captiveRefreshMs()` and `captiveValues()`; sensors refresh once a cycle by default.
* Refreshing does not keep the node awake; while it sleeps the values grey out.

#### How changes get to the node

* A change is POSTed as `<moduleid>/<leaf>`, queued as `set/<moduleid>/<leaf>`, and handled like a `set` from MQTT - so it is saved to the file system the same way.
* "Set WiFi" queues `set/wifi/<ssid>` with the password, then switches to that network once the password is saved.

See [Live values in the captive portal](https://github.com/mitra42/frugal-iot/blob/main/CLAUDE.md#live-values-in-the-captive-portal-valuesid) and [The status page](https://github.com/mitra42/frugal-iot/blob/main/CLAUDE.md#the-status-page-status) in the library's `CLAUDE.md`. Code is in [`src/system/captive.cpp`](https://github.com/mitra42/frugal-iot/blob/main/src/system/captive.cpp).

### Loops, periodic and infrequent 

Most of the time the sensor is running in a loop but things can happen on three different levels of frequency:

In each main.cpp we call e.g. `frugal_iot.configure_power(Power_Deep, 600000, 30000)`

This sets our "period" as 600000ms (10 minutes)

In the definition of the
* loop() is run every time the loop goes round. This happens very frequently - around once every 10ms.
* periodic() is run once for each period we define in the power setup so here it would be every 10 minutes. If we are sleeping, this is always once every time after we wake up 
* infrequent()  is run every time the loop goes round but it should check a timer to see whether it should run. Generally avoid using the timers unless necessary. See System_Discovery::infrequently() for an example.

### State retention - Node File System; MQTT broker, logger, RTC

State is stored in several places in the system. Wherever it's stored, it is conceptually following the message naming scheme /`orgid`/`projectid`/`nodeid`/`moduleid`/`leaf`[/`parameter`] for its hierarchy. 

`parameter` is optional, and in structures that cannot handle a variable number of fields the special parameter `value` is used for the value of the `leaf`.

#### Node File System

* Each node has its own file system in the `LittleFS` file format. 
* (We previously used `SPIFFS`, and you might still find references to this). 
* It's stored in a standard file hierarchy with the top level being the module, the next being the leaf, and the file name being the parameter or `value`. 
* There is an exception where the directory `wifi` has files, each of which is the SSID of a WiFi network, and the content is the password, e.g. `/wifi/myhome = secret`
* This file system can be flashed if you're using `platformio`, and in particular I use this to store the Wi-Fi networks that I expect the node to encounter. 
* Each module uses `readConfigFromFS()` to read its directory during the `setup()` process.
* Incoming `set` messages, are written to the file system with `writeConfigToFS` so the state is retained

#### Server

The server does not retain any state about nodes - though the Logger module it runs does. 
It does retain state about cookies for logged in users. 
Restarting the server clears this, so users have to login again.

#### MQTT broker

* Most state change messages are sent using `retain=true`, 
* which means the broker will keep a mapping between topic and value. 
* The node doesn't see these echoed back because it only subscribes to `set` messages. 
* UX gets the full copy of the state from these messages, since it has subscribed to the `.../node/#`

Currently, `set` messages are also sent with `retain=true`, but this is likely to change. This currently means that on startup a node subscribes to `.../node/set/#` and gets these messages sent again, but since they should have previously been received and stored on disk, there is no impact on node state.

Restarting the broker does NOT clear state, as its stored in a database, to remove it ...
```
pushd /var/lib/mosquitto
service mosquitto stop. # Stop mosquitto first, so it writes out its status
sudo rm mosquitto.db.save; sudo mv mosquitto.db mosquitto.db.save # Save a copy, just in ccase
service mosquitto start # Start mosquitto, will recreate `.db` 
service frugaliot restart # Reconnect to this mosquitto
```

#### logger - see back data

* The logger stores messages that are flagged in the `schema/modules.yaml` as`log=true` into CSV files. See `back data storage` above. 
* The logger typically also stores the current state of each node, although there is currently no way to access this. 
* Restarting the logger loses that state, but it will reload when it connects to the MQTT server

#### RTC

* During deep sleep, the RAM memory is cleared. 
* A few specific values that change frequently are stored in RTC memory, which survives deep sleep. 
* Currently, this includes just the timers and the total amount of time that sleep has happened for. 
* Power cycle clears this memory

#### Processors - including adding new ones

See [Supported Hardware](https://github.com/mitra42/frugal-iot/wiki/Supported-Hardware) for a comprehensive list of boards that the code has been tested on. 

In general Frugal IoT is intended to be processor agnostic, in practice it is tested and developed on a variety of ESP32 boards. 

All the code should work on ESP8266 based boards, but as ESP32's have gotten cheaper there is no longer a strong cost advantage with the older  ESP8266. 

Other processor candidates include STM, RPI and Arduino (ARM).

* STM - generally do not include communications (WiFi, BLE)
* Arduino (ARM) - currently more expensive than equivalent ESP32 boards and only really used by hobbyists.
* RPI - More expensive than ESP32, even for the smallest RPIs. 

So far - we haven't seen demand for anything except ESP32 and ESP8266, but would be happy to include support. Generally searching the code for "ESP32" would find places where there is currently board dependent code.  

Most likely the biggest challenge will be libraries that are specific to a processor, even between ESP8266 and ESP32 there are differences, in many cases because the ESP8266 libraries are often unmaintained. 
