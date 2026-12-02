#!/usr/bin/env python3
"""Draws wiring_soil_supermini.png (and .svg): capacitive soil probe and the Frugal-IoT battery pack
on an ESP32-C3 SuperMini - pins as examples/soil [env:supermini] and kopernik-soil.
Uses the wiring-diagrams skill (scripts/wiring.py)."""
import os, sys
sys.path.insert(0, os.path.expanduser("~/.claude/skills/wiring-diagrams/scripts"))
from wiring import Diagram
HERE = os.path.dirname(os.path.abspath(__file__))

# The pack is a block on the right: its 5V, GND and battery-sense leads line up with 5V, G and
# 3.3, and the sense lead drops one pin to 4 (as wiring_solar.png). The probe sits below it with
# its header facing left (GND, VCC, AOUT): 3 runs straight to AOUT; GND comes off the ground wire
# and crosses the sense lead once; 5 is on the far side, so it comes under the board and crosses
# AOUT once.
d = Diagram(1180, 860, "Soil moisture sensor on an ESP32-C3 SuperMini",
            "GPIO numbers are printed on the back of the board - shown here beside each pin")
b = d.board("esp32c3_supermini", x=150, y=200, width=380, pin_labels=True)
pitch = b["G"][1] - b["5V"][1]
pack = d.module(700, b["G"][1] - 85, "Battery pack", ["5V", "GND", "BAT"], side="left",
                pitch=pitch, w=250, h=170, note="see Building a battery pack")
d.wire(b["5V"], pack["5V"], "power")
d.wire(b["G"], pack["GND"], "ground")
d.wire(b["4"], pack["BAT"], "yellow", via=["x=560"])
p = d.soil_probe(x=620, y=b["4"][1] - 10, length=480, facing="left")
d.wire(d.junction(590, b["G"][1]), p["GND"], "ground", via=[f"y={p['GND'][1]}"])
d.wire(b["3"], p["AOUT"], "signal", via=["x=580"])
bottom = b.box[1] + b.box[3] + 40
d.wire(b["5"], p["VCC"], "power", via=["x=120", f"y={bottom}", "x=548"],
       label="5 powers the probe, only while it reads", label_at=2)
d.note(700, pack.box[1] - 16, "BAT: battery voltage through the 100k / 100k divider", size=13, colour="#b08a00")
d.note(p.box[0] + 20, p.box[1] + p.box[3] + 34, "Check the probe's labels: the pin order varies by brand", size=13, bold=True)
d.note(p.box[0] + 20, p.box[1] + p.box[3] + 60, "3 reads the probe", size=13, colour="#2ca02c")
print(d.save(os.path.join(HERE, "wiring_soil_supermini")))
