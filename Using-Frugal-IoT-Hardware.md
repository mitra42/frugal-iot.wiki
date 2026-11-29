# Using Frugal IoT Hardware

How to use the Frugal IoT sensor boards. Design files, BOMs, schematics and decision logs are in the repos, so this page covers use only. Sections still to be written are marked *(to be written)*.

### The boards

|                 | V0.2 WiFi                                                                 | V0.3 LoRa                                                             |
| --------------- | ------------------------------------------------------------------------- | --------------------------------------------------------------------- |
| Repo            | [`frugal-iot-hw-sensor`](https://github.com/mitra42/frugal-iot-hw-sensor) | [`frugal-iot-hw-lora`](https://github.com/mitra42/frugal-iot-hw-lora) |
| Processor       | ESP32-C3-WROOM-02U                                                        | ESP32-S3-WROOM-1U                                                     |
| Radio           | WiFi                                                                      | WiFi + SX1262 LoRa (Ra-01SH), band set in firmware                    |
| Antennas        | 1 x U.FL                                                                  | 2 x U.FL (WiFi, LoRa)                                                 |
| Size            | 64 x 37 mm                                                                | 84 x 37 mm                                                            |

Both boards:
* USB-C for power and programming.
* Single LiPo cell with onboard charger (TP4056), about 250 mA, or about 500 mA with the charge-current solder bridge.
* Switched 3.3 V sensor rail (`3V3_SW`), off during deep sleep.
* Screw terminals for sensors and RS485 (Modbus).
* Fit inside 40 mm pipe.
* Board can consume as low as average 4mA sending readings every 10 minutes

### Power connections

* `J1` USB-C.
* V0.2: `J4` cell, JST-PH. Check your cell's lead polarity against the "+" and "-" marks on the board - JST-PH cells are not wired consistently.
* V0.3...: J4 screw terminals for cell
* `J6` 5 V in, 2-way screw terminal marked SOLAR: pin 1 = +5 V, pin 2 = GND.
* `J6` is wired straight to USB-C VBUS. **Never power from both at once.**
* Path: VBUS -> charger -> cell. VBUS -> Schottky (SS34) -> VSYS. Cell -> P-FET -> VSYS when there is no VBUS. VSYS -> 3.3 V regulator(s).

### Using with solar

A panel goes on `J6`, or into the USB-C if it is a USB solar panel (regulated 5 V, as sold for security cameras).

#### Voltage limits

| Part                         | Limit                                     |
| ---------------------------- | ----------------------------------------- |
| TP4056 charger (both boards) | 4.0 - 8.0 V in                            |
| ME6211 (V0.2)                | 6.5 V absolute maximum                    |
| RT9080 (V0.3 and above)      | 6.5 V absolute maximum, 5.5 V recommended |

* The regulator sets the limit, not the charger. It sees VBUS minus about 0.3 V from the Schottky.
* Keep the panel's **open-circuit** voltage at or below about 6 V. "5 V" panels are often well above 5 V unloaded.
* Below 4.0 V the charger stops and the board runs from the cell.
* 12 V panels, or reversed panels, will destroy the board.
#### Protection

There is no clamp and no reverse-polarity protection on `J6`.

* Clamp: solder a 5.6 V, 1 W zener across the `J6` terminals, cathode to "+".
* It carries the panel's current once the voltage reaches the clamp. That is fine for a small panel; for a larger one choose a panel whose open-circuit voltage is at or below the clamp, or size the zener for the full panel wattage.
* It also clamps a reversed panel to about -0.7 V, which is slightly past the charger's -0.3 V rating. Check the polarity marks before connecting.
* Do not add a series Schottky: it costs 0.3 V, and a panel loaded to 4.3 V would then be at the charger's 4.0 V minimum.
* USB solar panels are already regulated and don't need a clamp.

#### Charging from a small panel

* The charger is linear: the cell gets the panel's current, not its power. There is no MPPT.
* If the panel can supply less than the charge current (250 mA default), its voltage collapses until the charger drops out below 4.0 V, then recovers and restarts. Charging continues in bursts and the charge LEDs flicker. The board keeps running from the cell. *(Expected from the datasheet; not yet measured on these boards.)*
* To reduce it, lower the charge current to about the panel's current. Charge current in mA is about 1200 / PROG resistor in kΩ (4.7 kΩ gives about 250 mA).
* No cell thermistor is fitted (TEMP is grounded). Don't charge a LiPo below 0 °C or above 45 °C.
* The charger is set for 4.2 V LiPo/Li-ion. Do not use LiFePO4 cells.

#### Cell size and C-rate

* Cells have maximum charge and discharge rates as multiples of capacity (C). A 500 mAh cell at 0.5C charge is 250 mA; at 2C discharge it is 1000 mA.
* Typical RC cells are 0.5C charge, 2C discharge. Check the label; if there isn't one, assume 0.5C charge.
* Salvaged vape cells (typically 280-500 mAh) are usually fine at about 1C charge; published testing cycled them at 1C. Don't charge them faster than their capacity in mA.
* Minimum cell (mAh) = charge current / charge C-rate. The default 250 mA needs 500 mAh at 0.5C, or 250 mAh at 1C. The 500 mA bridge needs 1000 mAh at 0.5C, or 500 mAh at 1C.
* A cell smaller than that needs a lower charge current: change the PROG resistor, or only charge from a panel that supplies less than the cell's limit. USB would still push the full 250 mA.
* Discharge: minimum cell (mAh) = peak current / discharge C-rate. WiFi bursts of about 350 mA at 2C need 175 mAh or more.
* Charging faster than the rating shortens the cell's life and can be dangerous.

#### Sizing

Both the charger and the regulators are linear, so current in = current out. Work in mAh, not mWh at 5 V.

* Average mA = (active mA x active fraction) + (sleep mA x sleep fraction).
* Daily need (mAh) = average mA x 24.
* Panel delivers (mAh) = panel mA at its working voltage x peak-sun hours. Use about 4 hours at mid-latitudes, less in winter or monsoon, and expect cheap panels to deliver less than the label.
* Cell (mAh) = daily need x days of cloud to ride through, plus margin.
* Example, V0.2 on a USB meter with no cell, awake about 5% of the time at 80-90 mA: 45 mAh in 9.5 hours = 4.7 mA average, so about 114 mAh a day. An 80 mA panel x 4 hours = 320 mAh, about 2.8 times that.
* Sleep current can dominate, so measure it over hours and count mAh, not an instantaneous reading.
* Rough result for that example: an 80 mA panel with a 350 mAh cell gives about 3 days of cloud cover and recharges in about a day.
* [Power calculations spreadsheet](https://docs.google.com/spreadsheets/d/1uf52g1Tz5vUOmPT7ifo2y7IX6wciBF0jvj8SmJdMxLk/edit?usp=sharing) - copy it (File > Make a copy) and enter your own panel, cell and device numbers.
* See also [Power design](https://github.com/mitra42/frugal-iot/wiki/Power-design) and [Power reduction](https://github.com/mitra42/frugal-iot/wiki/Power-reduction).

#### V0.3 (LoRa)

* A node that relays for others stays awake, so it draws far more than a sleeping WiFi sensor.
* A gateway keeps WiFi and LoRa on together (tens of mA continuously): use USB, or a larger panel and cell.
* The power budget with LoRa is still an open question - see `DECISIONS.md` (Q3, L11) in the repo.

### Wiring sensors by type *(to be written)*

* OneWire, I2C, analog, digital, RS485.
* Pin maps are in each repo's `DECISIONS.md` until this is written. See also [Pin usage on dev boards](https://github.com/mitra42/frugal-iot/wiki/Pin-usage-on-various-dev-boards).

### PlatformIO board definition *(to be written)*

* V0.2: env `fiot02`, in `firmware/platformio-env.ini` in the repo.

### Using with Arduino *(to be written)*

* Defining the board variable.
