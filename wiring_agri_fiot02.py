#!/usr/bin/env python3
"""Draws wiring_agri_fiot02.png (and .svg): SHT30/40, DS18B20 and capacitive soil probe, LiPo and
solar panel on the Frugal-IoT sensor board V0.2 - pins as examples/agri [env:fiot02].
Uses the wiring-diagrams skill (scripts/wiring.py)."""
import os, sys
sys.path.insert(0, os.path.expanduser("~/.claude/skills/wiring-diagrams/scripts"))
from wiring import Diagram
HERE = os.path.dirname(os.path.abspath(__file__))

# J2 reads GND, SDA, SCL, 3V3_SW | GND, S1, 3V3_SW | GND, S2, 3V3_SW top to bottom, so the SHT and
# DS18B20 leads are drawn in that order and run straight across. The probe is as in
# wiring_soil_fiot02.py: AOUT and VCC swap once. J4 (cell) and J6 (solar) are placed from the board drawing.
BX, BY, BW = 560, 120, 800
def at(px, py):  # a point on the board drawing, in the coordinates of a board at (60, 100)
    return (BX - 60 + px, BY - 100 + py)

d = Diagram(1540, 900, "Agriculture sensor on the Frugal-IoT sensor board V0.2",
            "Every sensor on a J2 / J12 screw terminal; cell on J4, panel on J6 (or a USB solar panel in the USB-C)")
b = d.board("frugal_iot_sensor_v02", x=BX, y=BY, width=BW)
pitch = b["SDA"][1] - b["GND"][1]

sht = d.module(270, (b["GND"][1] + b["3V3_SW"][1]) / 2 - 50, "SHT30 / SHT40", ["GND", "SDA", "SCL", "VCC"],
               side="right", pitch=pitch, w=220, h=100, note="in tube, 1 m cable")
d.wire(sht["GND"], b["GND"], "ground")
d.wire(sht["SDA"], b["SDA"], "signal")
d.wire(sht["SCL"], b["SCL"], "signal2")
d.wire(sht["VCC"], b["3V3_SW"], "power")

ds = d.module(270, b["S1"][1] - 40, "DS18B20", ["GND", "DATA", "VCC"],
              side="right", pitch=pitch, w=220, h=80, note="waterproof probe")
d.wire(ds["GND"], b["GND2"], "ground")
d.wire(ds["DATA"], b["S1"], "signal3")
d.wire(ds["VCC"], b["3V3_SW2"], "power")

p = d.soil_probe(x=30, y=b["S2"][1] + 70, length=480, facing="right")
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

d.note(40, 150, "Check the wire colours on your", size=13, bold=True)
d.note(40, 168, "SHT and DS18B20 cables - they vary", size=13, bold=True)
d.note(40, 380, "Pull-up for the DS18B20", size=13)
d.note(40, 398, "is already on the board", size=13)
d.note(40, p.box[1] + p.box[3] + 34, "Check the probe's labels: the pin order varies by brand", size=13, bold=True)
d.note(40, p.box[1] + p.box[3] + 60, "3V3_SW powers the sensors only while the board is awake", size=13, colour="#d62728")
d.note(cell.box[0] + cell.box[2] + 20, 745, "J4 (JST-PH): check the cell's\nlead polarity, it is not standard", size=13)
d.note(1240, 850, "J6: panel open-circuit voltage 6 V max", size=13)
print(d.save(os.path.join(HERE, "wiring_agri_fiot02")))
