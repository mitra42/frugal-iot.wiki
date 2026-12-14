#!/usr/bin/env python3
"""Draws wiring_agri_fiot04.png (and .svg): SHT30/40, DS18B20 and capacitive soil probe, LiPo and
solar panel on the Frugal-IoT sensor board V0.4 (frugal-iot-hw-sensor, branch v0.4).
Uses the wiring-diagrams skill (scripts/wiring.py) and its frugal_iot_sensor_v04 part.

J2 / J12 are as on V0.2, so the sensors are wired as in wiring_agri_fiot02.py: SENS1 (J2 pin 6, GPIO0)
has the 4.7k pull-up for the DS18B20, SENS2 (J2 pin 9, GPIO1) the 100nF filter for the soil probe.
V0.4 differences: J4 (cell) is a screw terminal, and on both J4 and J6 (solar) + is pin 1, the square
pad, on the RIGHT - so the panel is drawn with its + lead on top, and nothing crosses."""
import glob, os, sys
sys.path.insert(0, (glob.glob(os.path.expanduser("~/.claude/skills/**/wiring-diagrams*/scripts"), recursive=True)
                    + [os.path.expanduser("~/.claude/skills/wiring-diagrams/scripts")])[0])
from wiring import Diagram
HERE = os.path.dirname(os.path.abspath(__file__))

BX, BY, BW = 560, 120, 800
d = Diagram(1540, 900, "Agriculture sensor on the Frugal-IoT sensor board V0.4",
            "Every sensor on a J2 / J12 screw terminal; cell on J4, panel on J6 (or a USB solar panel in the USB-C)")
b = d.board("frugal_iot_sensor_v04", x=BX, y=BY, width=BW)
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

cm, cp = b["CELL-"], b["CELL+"]
cell = d.lipo(x=(cm[0] + cp[0]) / 2 - 85, y=700, leads="top", plus_left=False)
d.wire(cell["-"], cm, "ground", via=["y=660", f"x={cm[0]}"])
d.wire(cell["+"], cp, "power", via=["y=640", f"x={cp[0]}"])

sm, sp = b["SOLAR-"], b["SOLAR+"]
sun = d.solar_panel(x=1240, y=640, w=240, h=150, plus="top")
d.wire(sun["+"], sp, "power", via=[f"x={sp[0]}"])
d.wire(sun["-"], sm, "ground", via=[f"x={sm[0]}"])

d.note(40, 150, "Check the wire colours on your", size=13, bold=True)
d.note(40, 168, "SHT and DS18B20 cables - they vary", size=13, bold=True)
d.note(40, 380, "Pull-up for the DS18B20", size=13)
d.note(40, 398, "is already on the board", size=13)
d.note(40, p.box[1] + p.box[3] + 34, "Check the probe's labels: the pin order varies by brand", size=13, bold=True)
d.note(40, p.box[1] + p.box[3] + 60, "3V3_SW powers the sensors only while the board is awake", size=13, colour="#d62728")
d.note(cell.box[0] + cell.box[2] + 20, 745, "J4: screw terminal, + on the right\n(the square pad)", size=13)
d.note(1240, 850, "J6: a 5 V panel up to about 1 W\n(D6 clamps it at 5.6 V)", size=13)
print(d.save(os.path.join(HERE, "wiring_agri_fiot04")))
