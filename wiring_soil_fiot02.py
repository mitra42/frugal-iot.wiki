#!/usr/bin/env python3
"""Draws wiring_soil_fiot02.png (and .svg): capacitive soil probe, LiPo and solar panel on the
Frugal-IoT sensor board V0.2. Uses the wiring-diagrams skill (scripts/wiring.py)."""
import os, sys
sys.path.insert(0, os.path.expanduser("~/.claude/skills/wiring-diagrams/scripts"))
from wiring import Diagram
HERE = os.path.dirname(os.path.abspath(__file__))

# Probe on the left, header facing right: AOUT, VCC, GND top to bottom. J12 pins 8, 9, 10 are
# GND, SENS2, 3V3_SW top to bottom, so AOUT and VCC swap once. J4 (cell) and J6 (solar) are not in
# the part's pin map, so their pads are placed from the board drawing: J4 "-" left, "+" right;
# J6 "+" left, "-" right, as the silkscreen marks them.
BX, BY, BW = 560, 120, 800
def at(px, py):  # a point on the board drawing, in the coordinates of a board at (60, 100)
    return (BX - 60 + px, BY - 100 + py)

d = Diagram(1540, 900, "Soil moisture sensor on the Frugal-IoT sensor board V0.2",
            "Cell on J4, panel on J6 (or a USB solar panel in the USB-C) - check the + and - marks on the board")
b = d.board("frugal_iot_sensor_v02", x=BX, y=BY, width=BW)
p = d.soil_probe(x=30, y=b["S2"][1] + 70, length=480, facing="right")
ys = [b["GND3"][1], b["S2"][1], b["3V3_SW3"][1]]
d.wire(p["GND"], b["GND3"], "ground", via=["x=540", f"y={b['GND3'][1]}"])
d.wire(p["VCC"], b["3V3_SW3"], "power", via=["x=580", f"y={b['3V3_SW3'][1]}"])
d.wire(p["AOUT"], b["S2"], "signal", via=["x=600", f"y={b['S2'][1]}"])

cm, cp = at(246, 479), at(270, 479)
cell = d.lipo(x=cm[0] - 70, y=700, leads="top", plus_left=False)
d.wire(cell["-"], cm, "ground", via=[f"y=660", f"x={cm[0]}"])
d.wire(cell["+"], cp, "power", via=[f"y=640", f"x={cp[0]}"])

sp, sm = at(629, 511), at(658, 511)
sun = d.solar_panel(x=1240, y=640, w=240, h=150)
d.wire(sun["-"], sm, "ground", via=[f"x={sm[0]}"])
d.wire(sun["+"], sp, "power", via=[f"x={sp[0]}"])

d.note(40, p.box[1] + p.box[3] + 34, "Check the probe's labels: the pin order varies by brand", size=13, bold=True)
d.note(40, p.box[1] + p.box[3] + 60, "3V3_SW powers the probe only while the board is awake", size=13, colour="#d62728")
d.note(cell.box[0] + cell.box[2] + 20, 745, "J4 (JST-PH): check the cell's\nlead polarity, it is not standard", size=13)
d.note(1240, 850, "J6: panel open-circuit voltage 6 V max", size=13)
print(d.save(os.path.join(HERE, "wiring_soil_fiot02")))
