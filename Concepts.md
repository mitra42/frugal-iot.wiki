# DRAFT
**THIS IS A WORK IN PROGRESS - MUCH MORE TO BE ADDED THOUGH WHAT IS HERE SHOULD BE ACCURATE**

# Frugal IoT Concepts

This document is intended to give a high level overview of some of the concepts in Frugal IoT for developers, so its a good place to start and there should be links to more detailed versions. 

Currently there is no particular order to these, I am just trying to bring documentation together on concepts that in many cases bridge nodes, logger/server and client. 

To be covered below: 

* System Architecture
* LoRa - how we'll handle longer range communications outside of WiFi range
* Control - how parts are hooked together into control systems
* Back Data / Logging - how we keep track of, and serve, old data
* Interrupts
* Power
* Processors - including adding new ones
* Local Ops - own server on RPi etc
* UX (both its ugliness and composability)
* [Loops, periodic and infrequent](#loops-periodic-and-infrequent)
* Data Structures on Client
* Graphing
* [State retention - Node File System; MQTT broker, logger, RTC](#state-retention---node-file-system-mqtt-broker-logger-rtc)
* multilingual

And in other documents

* [Messages - the core of Frugal IoT](https://github.com/mitra42/frugal-iot/wiki/Data-flow-and-format#message-passing)
* [Naming - how messages are addressed](https://github.com/mitra42/frugal-iot/wiki/Data-flow-and-format#message-structure)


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

## Graphing

Frugal IoT graphs live MQTT sensor data over time. A graph shows one or more traces, each corresponding to a topic on the broker. There are two ways to get a graph: the standard dashboard creates one automatically, and any HTML page can embed one directly.

---

### How the logger stores data

The [frugal-iot-logger](https://github.com/mitra42/frugal-iot-logger) writes every message it receives to a CSV file on the server. Files are organised by topic path and date:

```
<logger-url>/<org>/<project>/<node>/<group>/<leaf>/YYYY-MM-DD.csv
```

Each row in the file is two columns: a Unix timestamp (milliseconds) and the value as a string.

```
1748900412000,23.4
1748900472000,23.6
```

The graph fetches these files by date when navigating back in time.

---

### The two elements

#### `<mqtt-graph>`

The outer container. It holds a Chart.js line chart on a canvas sized to 80 % of the viewport width and 60 % of the viewport height. It manages:

- The set of Y-axes (one axis per distinct physical quantity, alternating left/right).
- A shared X (time) axis.
- The ⬅︎ and ↺ navigation controls.
- A `datasets` array that Chart.js reads directly — child `<mqtt-graphdataset>` elements add and remove entries here.

If no `<mqtt-graph>` element exists in the page when a topic first needs one, `MqttTopic.createGraph()` creates one automatically and appends it to `#graph-container` if that element exists, otherwise to `<body>`.

#### `<mqtt-graphdataset>`

One trace within a graph. Each dataset holds a `data` array of `{time, value}` objects that Chart.js reads by reference — new live values appended to the array appear on the chart after `chart.update()` is called.

---

### Live data flow

When an MQTT message arrives for a topic that is graphed, `MqttTopic.message_received` pushes `{value, time}` onto `MqttTopic.data` (which is the same array the Chart.js dataset reads). It then calls `graphdataset.dataChanged()`, which calls `graph.dataChanged()`, which calls `chart.update()`. The chart redraws with the new point.

---

### Y-axis selection

Each `<mqtt-graphdataset>` needs a Y-axis. When a dataset is first added, `MqttTopic.yaxisid` searches the existing axes for one that matches the topic's name or leaf (e.g. `temperature`, `humidity`). The match is fuzzy — it checks for substring inclusion so `temperature2` will share an axis with `temperature`. If no matching axis is found a new one is created via `MqttGraph.addScale()`, which:

- Places axes alternately on the left (even) and right (odd) sides.
- Only draws grid lines for the first axis (to avoid a cluttered grid).
- Hides the axis display for `bool` topics (they are shown as a filled band, not a numeric axis).
- Sets the axis title to the translated name of the topic in the current language.

The result is that two temperature sensors share one axis, but temperature and humidity each get their own.

---

### Historical data — the back arrow

The graph starts showing only live data received since the page loaded. The ⬅︎ button loads the previous day's CSV files. Each click steps back one calendar day. The ↺ button returns to live-only view.

**What happens on ⬅︎:**

1. `MqttGraph.graphnavleft` computes the filename for the target date (`YYYY-MM-DD.csv`) and calls `addDataFrom(filename, first)`.
2. `addDataFrom` iterates over all child `<mqtt-graphdataset>` elements and calls `ds.addDataFrom(filename, first, cb)` on each in parallel (using the `async` library).
3. Each dataset calls `MqttTopic.addDataFrom`, which fetches `<logger-url>/<topicPath>/<filename>`, parses the CSV, and merges the historical rows with any live data already in the array. The `first` flag controls deduplication: on the first back-step, live data newer than the CSV's last timestamp is kept; on subsequent steps, only the CSV data for that day is kept.
4. Once all datasets have reported back, `chart.update()` redraws with the combined data.
5. If the CSV file does not exist (e.g. the device was offline that day), a single `null`-valued point is inserted at midnight so Chart.js draws a dotted gap rather than connecting across the missing period.

**What happens on ↺:**

`graphnavright` steps `dateFrom` forward. When it reaches today it resets to `null` (live-only). Each dataset's `removeDataBefore` trims the `data` array to remove rows older than the target date, then `chart.update()` redraws.

**Catching a new dataset up:** When a dataset is added to a graph that has already navigated back (e.g. you click a second sensor's graph icon while already looking at yesterday), `addDataLeft` is called. It fetches all the CSV files that have already been loaded — from today back to `dateFrom` — and loads them into the new dataset so it shows the same time range.

---

### Standard dashboard usage

In the normal dashboard (`<mqtt-wrapper>`), every `MqttTopic` element has a graph icon. Clicking it calls `MqttTopic.createGraph()`, which:

1. Determines the Y-axis via `yaxisid`.
2. Creates an `<mqtt-graphdataset>` element with the topic's name, type, color, min, max, and axis id, and sets `graphdataset.mt = this` so messages route back to it.
3. Appends the dataset to the graph (creating the graph if it doesn't exist yet).
4. Calls `addDataLeft` to load any CSV files already in view.

Clicking the icon again calls `removeFromGraph`, which removes the dataset from Chart.js and from the DOM, and resets `this.graphdataset` to null so the topic can be added again cleanly.

---

### Embedding a graph in your own page

Any HTML page can embed a live+historical graph without the full dashboard. Include `<mqtt-client>` to open the broker connection, then declare `<mqtt-graph>` with one `<mqtt-graphdataset>` child per trace:

```html
<!-- MQTT connection (can be hidden) -->
<mqtt-client server="wss://frugaliot.naturalinnovation.org/wss"></mqtt-client>

<mqtt-graph>
  <mqtt-graphdataset
    topic="dev/lotus/esp8266-fb94bb/sht/temperature"
    color="red" label="Office Temperature"
    min="0" max="50" type="float">
  </mqtt-graphdataset>
  <mqtt-graphdataset
    topic="dev/lotus/esp8266-fb94bb/sht/humidity"
    color="blue" label="Office Humidity"
    min="0" max="100" type="float">
  </mqtt-graphdataset>
  <mqtt-graphdataset
    topic="dev/lotus/esp8266-fb94bb/ledbuiltin/on"
    color="orange" label="LED" type="bool">
  </mqtt-graphdataset>
</mqtt-graph>
```

In the embedded case, each `<mqtt-graphdataset>` creates its own `MqttTopic` internally (via `makeTopic`) since there is no discovery tree to look one up from. The topic subscribes to the broker and receives live values; historical data is loaded from the logger in the same way as the standard dashboard.

**`<mqtt-graphdataset>` attributes:**

| Attribute | Required | Description |
|---|---|---|
| `topic` | yes | Full MQTT path, e.g. `dev/org/node/group/leaf` |
| `type` | yes | `float`, `int`, or `bool` |
| `color` | yes | CSS color name or `#rrggbb` |
| `label` | no | Legend label; defaults to the leaf name |
| `min` | no | Y-axis lower bound |
| `max` | no | Y-axis upper bound |
| `yaxisid` | no | Force a specific axis id (advanced use) |
