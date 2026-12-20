# Building a battery pack
<img width="320" alt="Solar panel plus battery pack" src="https://github.com/user-attachments/assets/bc3df67e-b29c-4a1e-a6ff-98cf6155bb51" />

This page describes how to build a small solar charged battery pack, for powering a Frugal-IoT node that is not near mains power. It is the "power-bank for IoT" that the [Agriculture sensor](https://github.com/mitra42/frugal-iot/wiki/Building-an-agriculture-sensor) uses, and it works with almost any dev board, because the board just sees a 5V USB supply.

It is a charger, a lithium cell and a booster, wired together and typically put in a length of pipe (optionally with the dev board). The parts cost about €5-8 including the solar panel, and everything can be bought (or built) in-country, so there is no need to ship batteries around.

Don't use an ordinary phone power-bank instead. Most of them switch off when the load drops below about 50mA, and a node in deep sleep draws far less than that, so the node loses power and never wakes up.

The design background, and the mistakes I made along the way, are in [Power Design](https://github.com/mitra42/frugal-iot/wiki/Power-design). Reducing how much power the node uses in the first place is in [Power Reduction](https://github.com/mitra42/frugal-iot/wiki/Power-reduction), and it is the cheapest way to shrink the battery and panel.

### Construction

Total time is probably a couple of hours the first time, then as little as 15 minutes per pack.
#### Prerequisites (tools)

* Soldering iron, and some practice with it. Most of the joints are wires to small boards, so a magnifier and clips to hold things help a lot, see [Tools and parts](https://github.com/mitra42/frugal-iot/wiki/Tools-and-parts).
* Multimeter - not optional here. You need it to check battery polarity before connecting anything, and to check the voltages once built.
* A USB power meter (the KWS-2302C in Tools and parts is the one I have) - to measure what your node actually draws, which the calculations below depend on.
* Wire strippers or diagonal pliers; heat shrink and a heat gun (or hair dryer); a saw or sharp knife to cut the pipe and notch it.
* Velcro cable ties, and some scrap foam to stop things rattling.
* PlatformIO or Arduino IDE (see Programming below).

Read the safety notes before starting - this is the one build where a mistake can start a fire.

#### Safety - lithium cells

* Never solder wires directly to an 18650. The metal doesn't solder easily, it is very easy to short the positive end, and overheating or shorting a cell can cause a dangerous fire. Use a holder.
* Check the polarity of every battery with the multimeter. Wire colors are not standardized, including on the little remote-control batteries.
* Keep the cell away from sharp edges, and don't leave it charging in the sun in a sealed box that has nowhere to go if it gets hot.
* Salvaged vape batteries are fine to use but test them first (see below), and don't rely on their thin wires being strong.
### Size it first

Do the numbers before you buy anything. It stops you overspending on a part that isn't the constraint (the battery and panel are the cheap parts, but the booster is not forgiving, and a bigger panel needs a bigger enclosure).

All of this is done in Wh (watt-hours) not mAh, because the mAh numbers are at different voltages. A "200mAh" cell is 200mAh at 3.7V, which is 0.74Wh, and the node runs at 5V. Mixing them up is the commonest mistake.

#### Step 1 - what does the node use

Measure it. Put the USB power meter between the pack's USB output (or a USB supply, for the test) and the dev board, run your real configuration, and read the average over an hour or so. Peaks are much higher than the average, so a quick glance at the meter is no use, you need the mAh total over a known time.

If you can't measure yet, estimate from the sleep cycle (see [Power Reduction](https://github.com/mitra42/frugal-iot/wiki/Power-reduction) for the modes):

```
I_avg = (I_awake x t_awake + I_sleep x (T - t_awake)) / T
```

e.g. a dev board with WiFi on draws about 150mA, awake for 30 seconds every 10 minutes (T = 600s), and about 1mA in deep sleep:

```
I_avg = (150 x 30 + 1 x 570) / 600 = 8.45mA
```

My test node running `Power_Deep, 300000, 30000` (30 seconds every 5 minutes) measured 8mA averaged over an hour. Reading hourly instead of every 10 minutes uses roughly 1/6 as much. A LoRa node that is a member of a mesh and running continuously will use a lot more.

Then the daily energy at 5V:

```
E_load (Wh/day) = 5V x I_avg (A) x 24
              = 5 x 0.008 x 24 = 0.96Wh/day
```

#### Step 2 - the battery

The battery has to carry the node through the night, and through bad weather. It is not only the night, because the node is always running from the battery (panel -> charger -> battery -> booster -> node), the panel never powers the node directly.

```
E_battery_side = E_load / booster_efficiency
Battery (Wh)   = E_battery_side x days_of_autonomy / usable_fraction
Battery (mAh)  = Battery (Wh) / 3.7 x 1000
```

My assumptions, which are rules of thumb and not measurements - replace them with your own where you can.

* booster efficiency 85%. This includes the booster's own consumption, which on the booster I use is about 1mA.
* usable fraction 80%. Don't run a lithium cell flat, it shortens its life, and the node will go to sleep below 3.4V anyway (see Battery monitoring).
* days of autonomy - 3 is a reasonable start for sun. Monsoon or winter somewhere cloudy, use more.

For the example: 0.96 / 0.85 = 1.13Wh per day on the battery side. For 3 days, 1.13 x 3 / 0.8 = 4.2Wh, which is about 1150mAh at 3.7V.

How the cells I use compare, for that same node (1.13Wh/day):

| Cell                               | Energy | Days of autonomy (80% usable) |
| ---------------------------------- | ------ | ----------------------------- |
| RC cell, 200mAh                    | 0.74Wh | 15 hrs                        |
| RC cell, 2000mAh                   | 7.4Wh  | 5                             |
| 18650, real capacity about 2500mAh | 9.25Wh | 6.6                           |
| 18650, real capacity about 3500mAh | 13Wh   | 9                             |

So the small 200mAh cell will just about get this node through one night taking one reading every 10 minutes, but would be comfortable for readings say every 30 minutes. Note too that capacity claims are wildly optimistic, I have paid about €1.46 for 18650s that said 9900mAh and are probably closer to 3500mAh. Plan on 2500-3500mAh for an 18650 unless you have tested it.

#### Step 3 - the solar panel

Panels are rated in Wp (watt-peak). A rough rule is that an optimally pointed panel gives the equivalent of about 4 hours of its rating per day at mid-latitudes, and much less in winter, in the monsoon, or if it is shaded or badly aimed. Size for your worst month, not summer.

```
E_panel_needed (Wh/day) = E_battery_side / charger_efficiency
Panel (Wp)              = E_panel_needed / (sun_hours x derating)
```

My assumptions again.

* charger and battery efficiency 80%
* derating 0.7, for dirt, angle, temperature and panels that don't match their label (many on AliExpress don't, see Power Design)
* sun hours 4 in a good place and season, 2 in a poor one, 1 for the worst case (monsoon, winter, shade)

For the example: 1.13 / 0.8 = 1.41Wh/day needed into the charger. So

| Sun hours | Panel needed |
|-----------|--------------|
| 4 | 0.5Wp |
| 2 | 1.0Wp |
| 1 | 2.0Wp |

So a real 3W panel is comfortable even in a bad month, and a thin film 1/2W panel is borderline. Add margin if you want the battery to recover quickly after a few dark days, because the panel has to refill what the cloudy days used, on top of the normal daily need.

Also check the charger's maximum charge current against what the panel can deliver. A bigger panel doesn't help beyond that.
#### Quick lookup

Same assumptions throughout, for 5V devices. The battery is for 3 days of autonomy.

| Average current | Load Wh/day | Battery (Wh) | Battery (mAh at 3.7V) | Panel, 4 sun hours | 2 sun hours | 1 sun hour |
|-----|-----|-----|-----|-----|-----|-----|
| 2mA | 0.24 | 1.1 | 290 | 0.13Wp | 0.25Wp | 0.5Wp |
| 4mA | 0.48 | 2.1 | 570 | 0.25Wp | 0.5Wp | 1.0Wp |
| 8mA | 0.96 | 4.2 | 1150 | 0.5Wp | 1.0Wp | 2.0Wp |
| 16mA | 1.92 | 8.5 | 2300 | 1.0Wp | 2.0Wp | 4.0Wp |
| 40mA | 4.8 | 21 | 5700 | 2.5Wp | 5.0Wp | 10Wp |

Past about 16mA average you are into multiple cells or a much bigger panel, and it is almost certainly cheaper to cut the node's consumption first.
### Components

Pick one of the three variants. Prices are approximate (in Euro, from Power Design, April 2026) and change a lot, so shop around. Many of these products do not match their advertised spec, especially solar panels, so test them.

Excluding the battery

| Item                                                                                       | Power 3                              | Notes                                                                                                                         |
| ------------------------------------------------------------------------------------------ | ------------------------------------ | ----------------------------------------------------------------------------------------------------------------------------- |
| &nbsp;                                                                                     | 5V-USB solar panel, salvaged battery |                                                                                                                               |
| [40mm pipe + end caps](https://www.aliexpress.com/item/1005009467392619.html)              | ~0.50                                | Offcuts of pipe should be free locally, and end caps are cheap at a plumbing supplier.                                        |
| [Solar panel](https://www.aliexpress.com/item/1005009983374214.html)                       | 6.34                                 | Check actual output. The 5V ones have a regulator built in and are sold for security cameras. Prices vary a lot, shop around. |
| [Booster](https://www.aliexpress.com/item/1005007013856492.html)                           | 0.45                                 | Must be this one, see below.                                                                                                  |
| [USB charger board](https://www.aliexpress.com/item/1005006610500821.html) (5V to lithium) | 0.16                                 | For USB, or USB equipped solar panels.                                                                                        |
| Cables                                                                                     | ~0.20                                |                                                                                                                               |
| Heat shrink                                                                                | 0.01                                 | Just a few mms to protect joints, wires etc                                                                                   |
| Zip tie                                                                                    | 0.01                                 | Plastic or velcro                                                                                                             |
| Resistors (100k) *2                                                                        | 0.02                                 |                                                                                                                               |
| **Total**                                                                                  | **7.60**                             |                                                                                                                               |

If you want to use a 18650 cell, allow about 1.65 for the cell and 0.45c for a [18650 holder](https://www.aliexpress.com/item/32466174116.html).
A free alternative is to use a salvaged battery from a vape, as I usually do.
 
<img width="100" alt="Battery pack from vape battery" src="https://github.com/user-attachments/assets/1e00563f-e9bf-4ab4-9f3b-703c3b6a6f25" />

Note all prices are approximate; there may be better sources for the same or equivalent items.
#### Why those parts

The booster is the hardest part to get right. A well designed node is a power-sipper, and lots of boosters can't cope with that: many switch off below about 20mA load, so the dev board loses power and never comes back from sleep, and many passive ones use as much as 20mA themselves, which is more than the node. Of the 8 I bought, 6 had one or other of these problems. The one linked above has about 1mA self-consumption and no minimum load, but I am dependent on one supplier and have not found it at in-country suppliers such as Robu.in. If you find another that works, please tell me.

The booster has 2 resistors, and you need to remove them both completely to get the right voltage.  The most common mistake is not to do this.  Measure it to be sure, before wiring to the dev board or you could fry the board. It often takes me two or three tries to fully remove them.

For the battery - 18650s need a holder, compact cells (the sort used in radio control, with a plug) don't, but cost more per mAh. Salvaged vape cells are free, come with wires, and are typically smaller than an 18650, which is fine with deep sleep.

### Wiring

![Wiring diagram for the battery pack](wiring_solar.png)

The wiring parts are

* solar panel (or USB) into the charger
* battery on the charger's battery connection
* the booster connected to the battery side of the charger (so it takes the battery's 3.7-4.2V and not the panel)
* the booster's USB output goes to the dev board
* a lead from the battery side of the booster to the dev board, through a voltage divider, so the node can read the battery voltage

Before you connect the dev board, put the multimeter on the booster's output and check you have 5V, with the battery in place, and with the panel connected in sunlight (the output should not change).

#### Battery sensor voltage divider

The dev board cannot measure 5V, so I always have it measure half the voltage, which needs a divider of two equal resistors, in series, between the battery positive and ground, with the pin between them.

Put it on the input of the booster, not on the output (that should always be 5V, so tells you nothing). Check that the voltage across the battery is the same as between the battery positive lead and the booster's negative, which it will be if the booster has a common ground.

![IMG_0079](https://github.com/user-attachments/assets/ba95594f-8995-4d41-8535-c6b034f7218b)

I've used 100kΩ resistors on most boards, and 220kΩ on another. The lead goes to a pin that can do `AnalogRead` on your dev board, see [Pin usage on various dev boards](https://github.com/mitra42/frugal-iot/wiki/Pin-usage-on-various-dev-boards).



![IMG_0068](https://github.com/user-attachments/assets/6d0570d6-b71d-4f7d-8133-0e7a60ba2356)

### Putting it together

![IMG_0069](https://github.com/user-attachments/assets/63e74386-ac6d-4f42-93fa-1382bde287b7)

The best way I have found is to solder the charger and booster together, and then hold them together securely with a [velcro cable tie](https://www.aliexpress.com/item/1005007079368553.html), along with the battery holder (Power 1 and 2) or the vape battery (Power 3).

![IMG_0070](https://github.com/user-attachments/assets/56d72c83-1fc8-4890-9704-19806c368318)

Put the lot in a piece of 40mm pipe with some foam to hold it in place. Cut a notch in the pipe and one in the end cap for the wires to leave through, so the cap and pipe together squeeze the cable insulation and help seal it. See [Construction tips and tricks](https://github.com/mitra42/frugal-iot/wiki/Construction-tips-and-tricks) for more on cables and pipes.

![IMG_0071](https://github.com/user-attachments/assets/4149726d-f2e0-4ba1-9a96-528ae8eb63c5)

I chose a pipe because larger ABS boxes (e.g. electrical junction boxes) cost more, and a box long enough for an 18650 wastes space. It needs sealing if it will be rained on, and it has no easy mounting points, so zip tie it to something.

In most cases I use slightly longer pipe and house the dev board in the pipe too, as shown in the picture of a temperature/humidity sensor at the top.

### Testing

Before it goes outside.

* Multimeter on the booster output: 5V.
* Leave a node running on it and check, over a few hours, that it keeps running and that the battery voltage reading is sensible.
* Put the panel in the sun and check that the battery voltage rises.
* With the USB power meter, measure what the node really uses, from the booster's output, and redo the sizing above with the real number.
### Programming - battery monitoring

Many chips and dev boards behave badly as voltage drops ("brown out"), and if the power then comes back they may not recover without a manual reset. In particular the RTC on an ESP32 can be corrupted. The fix, in many (but not all) cases, is to watch the battery, and when it gets low, use far less power.

Frugal-IoT does this if it can read the battery. In your `platformio.ini` define the pin and the divider, e.g. from [`examples/agri`](https://github.com/mitra42/frugal-iot/tree/main/examples/agri)

```
    -D SENSOR_BATTERY_PIN=0
    -D SENSOR_BATTERY_VOLTAGE_DIVIDER=2
```

and the example calls `frugal_iot.configure_battery(SENSOR_BATTERY_PIN)`, which has to come before the other sensors are added. The divider is the ratio of the two resistors, 2 for a pair of equal ones. Check the pin in the example matches what you soldered.

On each wake, before the radios are turned on, it reads the voltage, and if that is below 3400mV it goes straight back to deep sleep, by default for 15 minutes (`SYSTEM_POWER_LOW_MV` and `SYSTEM_POWER_LOW_MS` in `platformio.ini` if you want to change them). In my experiments this keeps the device alive, but not sending data, until the voltage recovers, typically when the sun starts charging in the morning.

If you see this regularly then the battery is too small to get the node through the night, or the panel is too small, or badly positioned, to charge it each day. Go back to the calculations above. The battery voltage is also sent as a reading, so you can watch it on the Frugal IoT dashboard.

For the rest of the node follow the instructions at [Getting Started](https://github.com/mitra42/frugal-iot/wiki/Getting-Started).

### Troubleshooting

* **Node never comes back from sleep:** almost certainly the booster, it is switching off at low load. Measure the output during the sleep period, it should still be 5V.
* **Works for a day then dies:** battery or panel too small, check the sizing above and the battery reading, and check what is really in the cell. Also check the panel really produces what it claims, with the multimeter in the sun.
* **Won't charge:** check polarity and the connections. Some chargers refuse to charge a cell that has been discharged too far, the one recommended above is pretty good about this.
* **Battery reading is wrong or jumps around:** check the divider is on the booster input (not the output), that the grounds are shared, and that you are on an analog capable pin. A floating pin reads as a flat battery and will put the node to sleep, `-D SENSOR_BATTERY_NONE` turns the board default off if you have no battery connected.
* **Getting hot:** disconnect it, and check for a short. Do not carry on.

If you get stuck - please [open an issue on Github](https://www.github.com/mitra42/frugal-iot/issues/new). You will need an account, but it's free.
	