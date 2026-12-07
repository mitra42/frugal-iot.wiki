#!/usr/bin/env python3
"""Draws wiring_agri_supermini.png (and .svg): SHT30/40, DS18B20, capacitive soil probe and the
Frugal-IoT battery pack on an ESP32-C3 SuperMini with screw terminals on both sides - pins as
examples/agri [env:supermini]. Uses the wiring-diagrams skill (scripts/wiring.py)."""
import os, sys
sys.path.insert(0, os.path.expanduser("~/.claude/skills/wiring-diagrams/scripts"))
from wiring import Diagram
HERE = os.path.dirname(os.path.abspath(__file__))

# Left edge 5,6,7,8,9,10,20,21 and right edge 5V,G,3.3,4,3,2,1,0, top to bottom. DS18B20 VCC/DATA
# on 5/6 with the 4.7k across them; its GND goes over the top to G (shared with the pack, the one
# crossing, over the 5V wire). SHT GND/VCC/SDA/SCL on 7/10/20/21, in order. Pack 5V/GND straight
# across; BAT drops to 4. Soil probe header facing left reads GND, VCC, AOUT = 3, 1, 0 in order.
d = Diagram(1560, 900, "Agriculture sensor on an ESP32-C3 SuperMini",
            "Screw terminals soldered along both sides. GPIO numbers are printed on the back of the board - shown here beside each pin")
b = d.board("esp32c3_supermini", x=520, y=200, width=380, pin_labels=True)
pitch = b["6"][1] - b["5"][1]
L = b["5"][0]

ds = d.module(60, b["5"][1] - 90, "DS18B20", ["GND", "VCC", "DATA"], side="right", pitch=pitch, w=220, h=180,
              note="waterproof probe")
d.wire(ds["VCC"], b["5"], "power")
d.wire(ds["DATA"], b["6"], "signal3")
r = d.resistor(420, b["5"][1], 420, b["6"][1], label="4.7k",
               bands=("#ffd700", "#8a2be2", "#d62728", "#c9a227"))
d.junction(420, b["5"][1]); d.junction(420, b["6"][1])
d.wire(ds["GND"], b["G"], "ground", via=["x=330", "y=170", "x=950", f"y={b['G'][1]}"])

sht = d.module(60, (b["10"][1] - pitch + b["21"][1]) / 2 - (4 * pitch + 20) / 2, "SHT30 / SHT40", ["GND", "VCC", "SDA", "SCL"],
               side="right", pitch=pitch, w=220, h=4 * pitch + 20, note="in tube, 1 m cable")
d.wire(sht["GND"], b["7"], "ground", via=["x=440", f"y={b['7'][1]}"])
d.wire(sht["VCC"], b["10"], "power")
d.wire(sht["SDA"], b["20"], "signal")
d.wire(sht["SCL"], b["21"], "signal2")

pack = d.module(1040, b["G"][1] - 85, "Battery pack", ["5V", "GND", "BAT"], side="left",
                pitch=pitch, w=250, h=170, note="see Building a battery pack")
d.wire(b["5V"], pack["5V"], "power")
d.wire(b["G"], pack["GND"], "ground")
d.wire(b["4"], pack["BAT"], "yellow", via=["x=990"])

p = d.soil_probe(x=1040, y=b["1"][1] - 48 - 26 + 0, length=480, facing="left")
d.wire(b["3"], p["GND"], "ground", via=["x=940"])
d.wire(b["1"], p["VCC"], "power", via=["x=970"])
d.wire(b["0"], p["AOUT"], "signal", via=["x=1000"])

d.note(975, 130, "DS18B20 GND and the pack GND\nshare the G terminal", size=13)
d.note(1040, pack.box[1] - 16, "BAT: battery voltage through the 100k / 100k divider", size=13, colour="#b08a00")
d.note(40, 140, "4.7k pull-up between DS18B20 VCC and DATA,", size=13)
d.note(40, 158, "inline in its lead", size=13)
d.note(40, 800, "Check the wire colours on your SHT and DS18B20 cables - they vary", size=13, bold=True)
d.note(40, 822, "5, 10 and 1 power the sensors, and 7 and 3 ground them, only while reading", size=13, colour="#d62728")
d.note(p.box[0] + 20, p.box[1] + p.box[3] + 34, "Check the probe's labels: the pin order varies by brand", size=13, bold=True)
d.note(560, 760, "Don't use 2, 8 or 9", size=13)
print(d.save(os.path.join(HERE, "wiring_agri_supermini")))
