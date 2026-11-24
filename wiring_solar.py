#!/usr/bin/env python3
"""Draws wiring_solar.png (and .svg): solar panel -> TP4056 charger -> 18650 cell, charger OUT ->
mini boost board -> ESP32-C3 SuperMini, with a 100k/100k divider across the cell read on pin 4.
Uses the wiring-diagrams skill in ~/.claude/skills/wiring-diagrams."""
import os, sys
sys.path.insert(0, os.path.expanduser("~/.claude/skills/wiring-diagrams/scripts"))
from wiring import Diagram
HERE = os.path.dirname(os.path.abspath(__file__))

# Power flows right to left, because the SuperMini's 5V / G / 4 side is printed on its right.
# Charger left end, top to bottom: OUT-, B-, B+, OUT+. The cell sits between charger and booster,
# so OUT- goes over it and OUT+ under it, and B-/B+ reach its two ends without crossing anything.
# The booster is drawn from its back (IN/OUT printed there): OUT+ top-left, OUT- bottom-left,
# IN- top-right, IN+ bottom-right - which lines up with OUT- over the top and OUT+ from below.
# The divider's tap has to get out of that loop, so the yellow wire crosses OUT+ once.
d = Diagram(1460, 720, "Solar charging and battery sense for an ESP32-C3 SuperMini",
            "Charger from the front; booster from the back, where IN, OUT and the voltage table are printed")
b = d.board("esp32c3_supermini", x=60, y=150, width=300, pin_labels=["4"])
boost = d.boost_mini(x=450, y=b["5V"][1] - 24)
cell = d.cell_18650(x=740, y=280)
chg = d.tp4056(x=850, y=300)
sun = d.solar_panel(x=1150, y=290)

# Solar into the charger
d.wire(sun["-"], chg["-"], "ground", via=["x=1085"])
d.wire(sun["+"], chg["+"], "power", via=["x=1085"])
# Charger to the cell
d.wire(chg["B-"], cell["-"], "ground", via=["x=815", "y=235", f"x={cell['-'][0]}"])
d.wire(chg["B+"], cell["+"], "power", via=["x=815", "y=530", f"x={cell['+'][0]}"])
# Charger OUT to the booster: OUT- over the cell, OUT+ under it
d.wire(chg["OUT-"], boost["IN-"], "ground", via=["x=835", "y=150", "x=640"])
d.wire(chg["OUT+"], boost["IN+"], "power", via=["x=835", "y=570", "x=615"])
# Booster to the load
d.wire(boost["OUT+"], b["5V"], "power")
d.wire(boost["OUT-"], b["G"], "ground")
# 100k / 100k across the cell, tap to pin 4
dx = 680
top, bot = cell["-"][1], cell["+"][1]
tap = (dx, (top + bot) / 2)
d.wire(d.junction(dx, top), cell["-"], "ground", width=3)
d.wire(d.junction(dx, bot), cell["+"], "power", width=3)
d.resistor(dx, top, dx, tap[1], "100k")
d.resistor(dx, tap[1], dx, bot, "100k")
d.junction(*tap)
d.wire(tap, b["4"], "yellow", via=["x=655", "y=615", "x=400"])

d.note(410, 645, "4 reads half the battery voltage through the two 100k", size=13, colour="#b08a00")
d.note(865, 490, "OUT− is not B−: the protection\ncircuit sits between them", size=13)
d.note(450, 172, "Bridge A/B for 5 V (see back)", size=13)
print(d.save(os.path.join(HERE, "wiring_solar")))
