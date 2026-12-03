## Graphing

Frugal IoT draws sensor readings over time in two places:

- **The dashboard graph** — `<mqtt-graph>`, a panel under the cards. Tap the graph icon beside a reading and it joins the graph as a line. It shows live MQTT readings as they arrive, and history from the server going back as far as you ask. It can also be embedded in any HTML page.
- **graph.html** — a page that draws one chart of history from the server, with everything it shows
  given in its URL. It has no MQTT and no live readings. It is what the 🔗 button on the dashboard graph,
  and the MCP tool `graph_link`, hand out — a link that can be bookmarked or sent to anyone who may read
  the same readings.

Both use Chart.js with the same time axis, colours, gap drawing, y-axis toggle and pinch-zoom (all in
`graph.js`). The design, with the reasoning for each choice, is in
[docs/GRAPH_PLAN.md](https://github.com/mitra42/frugal-iot-client/blob/main/docs/GRAPH_PLAN.md) in the
client repository.

---

### Where the history comes from

The [frugal-iot-logger](https://github.com/mitra42/frugal-iot-logger) writes every reading it receives
to a CSV file on the server, one file per topic per day:

```
<logger-url>/<org>/<project>/<node>/<group>/<leaf>/YYYY-MM-DD.csv
```

Each row is a Unix timestamp in milliseconds and the value as a string:

```
1748900412000,23.4
1748900472000,23.6
```

There are two ways to read them:

- **Day files**, fetched one at a time from `<logger-url>` — every reading. The dashboard graph uses
  these when it is showing days.
- **`GET /api/data`** on the server — any period, for many topics at once, either every reading or
  summarised into time buckets (mean, min, max and count per bucket). The dashboard graph uses this for
  weeks and months, and graph.html for everything. It is described in the server's
  [API.md](https://github.com/mitra42/frugal-iot-server/blob/main/API.md), section 6.2.

---

### Using the dashboard graph

The controls sit under the chart:

```
⬅︎   D   W   M   ↺                                   🔗
```

The graph always shows **a count of one unit**: 1 day, 2 weeks, 3 months. The unit in use is bold.

| Control | What it does |
|---|---|
| **D**, **W**, **M** | Switch to 1 day, 1 week or 1 month |
| **⬅︎** | One more of the unit: 2 days, 3 weeks … |
| **↺** | One less. From 1 week it goes to 6 days, and from 1 month to 3 weeks. From 1 day it goes to 0: only the live readings that arrive from now on |
| **🔗** | Share the graph as a graph.html link (see below) |

It starts at D with a count of 0, so a new graph shows only live readings until you press ⬅︎ or a unit.

- **Days** are every reading, read a day file at a time; a day is since midnight.
- **Weeks and months** are summarised by the server, in 1-hour buckets for weeks and 6-hour buckets for
  months. Each line is drawn as its mean, with a lighter band from its min to its max. Live readings keep
  arriving after the last bucket.

**The y axis** fits the readings shown, so a reading that barely moves — a battery's voltage, air
pressure — still shows its change. **Tap or click an axis** to switch it to the reading's full range
(its configured min to max) and back.

**Zooming:** with two fingers on a phone, pinch to zoom the time axis and drag to pan; one finger still
scrolls the page. On a laptop, pinch on the trackpad. Double-tap, or use any of the controls, to go back
to the whole period.

**Gaps:** where a reading went quiet for much longer than it usually does — three times its usual
spacing, or 1½ buckets for weeks and months — the line is drawn grey and dashed across the gap, so an
hour with no readings does not look like a steady hour. A day with no file at all is drawn the same way.

**Colours:** each line takes the colour the schema gives its kind of reading, unless that is too close
to a line already drawn. Then it takes whichever of a fixed set of distinct colours stands furthest
from those already on the graph.

---

### Sharing — graph.html

🔗 gives a graph.html link for the same lines over the same period. On a phone it opens the share
sheet; elsewhere the link is copied, and the button shows ✓. The link:

- names each line's topic as a `device=`;
- gives the period as a time back from now (`from=-14d`), so it shows the latest readings whenever it is
  opened, and the bucket for weeks or months;
- has a title made from the project and the kinds of reading, e.g. `Lotus: Temperature, Humidity`.

What the shared page shows differs from the dashboard graph in a few ways: it has no live readings; a
day is the last 24 hours rather than since midnight; a graph showing only live readings is shared as one
day; and its axes are grouped by unit, so its colours can differ.

#### The graph.html URL

```
graph.html?device=dev/lotus/+/sht/temperature&from=-7d&bucket=1h&title=Lotus+temperatures&tz=Asia/Kolkata&lang=en
```

| Parameter | Description |
|---|---|
| `device` | What to draw: a field (`dev/lotus/esp32-a1b2c3/sht/temperature`), a module (`…/sht`) or a whole node. Repeat it, or separate several with commas. `+` matches any one level, so `dev/lotus/+/sht/temperature` is that field on every node in the project |
| `from`, `to` | The period: ISO 8601 (`2026-11-01`), milliseconds since 1970, or a time back from now — `-7d`, `-12h`, `-30m`. `to` defaults to now |
| `bucket` | Optional: summarise into buckets of this length (`15m`, `1h`, `1d`), drawn as a mean with a min–max band. Without it, every reading |
| `tz` | Optional: the time zone buckets line up with and times are shown in, e.g. `Asia/Kolkata`. Defaults to the viewer's own |
| `title` | Optional: the heading. Defaults to "Readings" |
| `lang` | Optional: the page's language |

The page turns this into one `/api/data` request. `device`, `bucket` and `tz` pass through unchanged; a
relative `from` or `to` is worked out in the browser, since `/api/data` takes only dates and timestamps;
`agg=mean,min,max` is added when there is a bucket. `title` and `lang` stay on the page. Device names in
the legend come from the server's `/api/locations`, so a device shows the name it was given even when it
is offline.

graph.html is only sent to someone signed in, and shows only the projects they may read — sharing a link
does not share access.

---

### How the dashboard graph is built

#### The two elements

**`<mqtt-graph>`** is the chart. It holds:

- the y axes, one per kind of reading (alternating left and right), and the shared time axis;
- the controls;
- a `datasets` array that Chart.js reads directly. Each line is three entries: its min band, its max
  band (empty except for weeks and months), and the line itself. Chart.js finds a line's points by its
  place in this array, so it only changes when a line is added or removed — and the chart is rebuilt then.

If there is no `<mqtt-graph>` when a reading is first graphed, `MqttTopic.createGraph()` makes one and
puts it in `#graph-container` if the page has one (the card dashboard does), otherwise at the end of
`<body>`.

**`<mqtt-graphdataset>`** is one line. Its `data` array of `{time, value}` is the topic's own
`MqttTopic.data`, which Chart.js reads by reference.

#### Live readings

When an MQTT message arrives for a topic, `MqttTopic.message_received` pushes `{value, time}` onto
`MqttTopic.data` — the array the line draws — and, if the topic is graphed, calls
`graphdataset.dataChanged()`, which updates the chart.

Anything that changes that array must use its own methods (`push`, `splice`), never `data.length = 0`:
Chart.js keeps its own copy of the points and follows the array through those methods.

#### Y axes

When a line is added, `MqttTopic.yaxisid` looks for an axis whose name matches the topic's name or leaf
— loosely, so `temperature2` shares an axis with `temperature`. If none matches, `MqttGraph.addScale()`
makes one:

- alternately on the left and right, with grid lines only for the first;
- titled with the reading's translated name and unit, e.g. "Temperature (°C)";
- fitted to the data, with the reading's min to max kept for the tap-to-toggle;
- for `bool` readings, fixed from false to true and not drawn.

So two temperature sensors share one axis, while temperature and humidity get one each.

#### Days

`dayBack()` works out the next day's file name and calls `addDataFrom(filename, first)`, which asks
every line to fetch `<logger-url>/<topicPath>/<filename>` (`MqttTopic.addDataFrom`), parse the CSV and
merge it with what the line already has. Days are loaded newest first and one at a time, since each
merge assumes the days after it are already in. A missing or unreadable file puts a `null` point at that
midnight, which the line draws as a gap. Stepping forward (`dayForward()`) trims the readings before the
new start.

#### Weeks and months

`loadBuckets()` asks `/api/data` for **every line in one request** — Each line's `data` becomes its bucket means, followed by any live readings since the last bucket, and its band gets the min and max. A period with no readings is shown as empty. If the server is busy it
retries once, after the time it asks for; if you click again before an answer arrives, only the latest
answer is drawn.
#### Adding a line

On the card dashboard, the graph icon beside a reading calls `MqttTopic.createGraph()`, which:

1. finds or makes the y axis (`yaxisid`);
2. creates an `<mqtt-graphdataset>` with the topic's name, type, colour, min, max and axis, and sets
   `graphdataset.mt` so readings reach it;
3. adds it to the graph, which gives it a colour (`assignColor`) and its band, creating the graph if need be;
4. calls `addDataLeft()`, which loads the same period the graph is already showing — the day files
   already loaded, or the buckets for weeks and months.

Tapping the icon again does not remove the line. `MqttTopic.removeFromGraph()` does, for a page that
wants to swap lines (`dashboard_example.html` uses it).

---

### Embedding a graph in your own page

Any HTML page can have a live and historical graph without the dashboard. Include `<mqtt-client>` to
connect to the broker, then an `<mqtt-graph>` with one `<mqtt-graphdataset>` per line:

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

Each `<mqtt-graphdataset>` makes its own topic (`standaloneTopic()`), since there is no discovery tree to
find one in. It subscribes to the broker for live readings, and history is loaded as on the dashboard.
With no `/config.json` on such a page, history is read from `/data` on the server the modules were
loaded from; that needs a login, so a page on another site shows gaps instead of history. The weeks and
months views ask `/api/data` on the page's own server, so they only work on a page the Frugal IoT server
serves.

**`<mqtt-graphdataset>` attributes:**

| Attribute | Required | Description |
|---|---|---|
| `topic` | yes | Full MQTT path, e.g. `dev/org/node/group/leaf` |
| `type` | yes | `float`, `int`, or `bool` |
| `color` | yes | CSS colour name or `#rrggbb`. A line whose colour is too close to one already drawn gets a distinct one instead |
| `label` | no | Legend label; defaults to the leaf name |
| `min` | no | The axis's lower bound when switched to its full range (the axis fits the data until tapped) |
| `max` | no | The axis's upper bound when switched to its full range |
| `yaxisid` | no | Force a specific axis id (advanced use) |
