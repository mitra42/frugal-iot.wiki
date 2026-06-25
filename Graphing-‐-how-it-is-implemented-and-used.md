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
