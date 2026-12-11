# Using Frugal IoT Hardware

How to use the Frugal IoT sensor boards. Design files, BOMs, schematics and decision logs are in the repos, so this page covers use only.
![[IMG_0820 1.jpeg]]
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

### Wiring sensors by type

All sensor power comes from `3V3_SW`, which is off in deep sleep, so sensors lose power (and any state) between readings. All signals are 3.3 V: never connect a 5 V signal to a GPIO.

#### Connectors (V0.2)

Each 10-way connector is two 5-way screw blocks side by side (J2 + J12, J3 + J13). Pin labels are on the back of the board.

| Pin | J2 / J12 (sensors) | J3 / J13 (RS485 + spares) |
| --- | ------------------ | ------------------------- |
| 1   | GND                | GND                       |
| 2   | SDA (GPIO6)        | RS485 A                   |
| 3   | SCL (GPIO7)        | RS485 B                   |
| 4   | 3V3_SW             | 3V3_SW                    |
| 5   | GND                | GND                       |
| 6   | SENS1 (GPIO0)      | GPIO2                     |
| 7   | 3V3_SW             | 3V3_SW                    |
| 8   | GND                | GND                       |
| 9   | SENS2 (GPIO1)      | GPIO4                     |
| 10  | 3V3_SW             | 3V3_SW                    |

* `J5` (unfitted pads): GND, GPIO10, 3V3_SW. GPIO10 is RS485 DE, so it is only free on a board built without RS485.
* GPIO2 is a strapping pin: a sensor must not pull it low at reset.
* Other pins the library uses: GPIO3 battery sense (cell / 2), GPIO5 `3V3_SW` enable (LOW = on), GPIO8 status LED (LOW = on), GPIO9 BOOT button, GPIO18/19 USB.

#### Recommended pins (V0.2)

| Type                                           | Connect to                                              | Build flag                                                                                  | Notes                                                                                                                                                                                                                                                                      |
| ---------------------------------------------- | ------------------------------------------------------- | ------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| I2C (SHT, BMP280, ENS160, BH1750...)           | J2 pins 1-4: GND, SDA, SCL, 3V3_SW                      | none - the library defaults to GPIO6/7                                                      | Pull-ups are on the board (on `3V3_SW`). Several sensors can share the bus if their addresses differ.                                                                                                                                                                      |
| OneWire (DS18B20)                              | SENS1, J2 pin 6, with GND and 3V3_SW from pins 5 and 7  | `-D SENSOR_DS18B20_PIN=0`                                                                   | 4.7k pull-up (R18) fitted. Several probes can share the pin; each is bound to its sensor in the captive portal (`set/<sensorid>/id`).                                                                                                                                      |
| Analog (resistive or capacitive soil, voltage) | SENS2, J2 pin 9, with GND and 3V3_SW from pins 8 and 10 | `-D SENSOR_SOIL_PIN=1`                                                                      | 100 nF filter (C12) fitted. Keep the input at or below 3.3 V. More analog inputs: GPIO4 (J13 pin 9), or GPIO2 (J13 pin 6) if the sensor can't pull it low at reset.                                                                                                        |
| Digital in/out (buttons, relays, DHT...)       | SENS1, SENS2, GPIO4, or GPIO2 with care                 | set in the sketch                                                                           | SENS1 has the pull-up fitted, so it suits open-drain/button inputs; SENS2's filter cap slows fast signals.                                                                                                                                                                 |
| RS485 / Modbus (soil probes, ultrasonic)       | J3 pin 2 = A, pin 3 = B, GND on pin 1                   | `-D SENSOR_SOILMODBUS_WANT` (or another Modbus sensor), which turns on `SYSTEM_MODBUS_WANT` | Transceiver (SP3485) fitted by default; the library sets UART pins and DE. Check the probe's supply voltage: many need 5 V or more, and the board only provides 3.3 V on `3V3_SW`. Wiring to the `+` on the Solar connector will work, but only when powered from the USB. |
| Serial (TTL UART)                              | J3 pins 2 (RX, GPIO20) / 3 (TX, GPIO21)                 | set in the sketch                                                                           | Only with the RS485 transceiver (U5) left off and JP2/JP3 cut 1-2 and bridged 2-3. The ROM boot log appears on TX at reset.                                                                                                                                                |

See also [Pin usage on dev boards](https://github.com/mitra42/frugal-iot/wiki/Pin-usage-on-various-dev-boards).

#### V0.3 (LoRa)

Same connector layout as V0.2 (J2/J12 sensors, J3/J13 RS485 + spares), different GPIOs:

| Signal                    | V0.2 GPIO | V0.3 GPIO |
| ------------------------- | --------- | --------- |
| SDA / SCL (J2 pins 2, 3)  | 6 / 7     | 17 / 18   |
| SENS1 (J2 pin 6)          | 0         | 4         |
| SENS2 (J2 pin 9)          | 1         | 5         |
| J13 pin 6 / pin 9         | 2 / 4     | 1 / 2     |
| Battery sense             | 3         | 6         |
| `3V3_SW` enable (LOW = on) | 5        | 15        |
| Status LED (LOW = on)     | 8         | 21        |
| RS485 DE                  | 10        | 38        |
| UART RX / TX (RS485)      | 20 / 21   | 44 / 43   |
| LoRa NSS, SCK, MOSI, MISO | -         | 8, 9, 10, 11 |
| LoRa RESET, BUSY, DIO1    | -         | 12, 13, 14 |

* All V0.3 sensor and spare inputs are on ADC1, so analog reads work with WiFi on, and none of them are strapping pins.
* `J5` is a 2 x 5 block of unfitted holes with six spare GPIOs (36, 39, 41, 42, 47, 48), GND and 3V3_SW.
* The LoRa radio has its own always-on regulator, not `3V3_SW`.
* The library knows these pins: build with `-D ARDUINO_FIOT03` (env `fiot03`, below), and only the sensor inputs need setting.

### PlatformIO board definition

* V0.2 is env `fiot02`. It is in `platformio.ini` in frugal-iot-demo and in the library examples `sht`, `blinken` and `agri`.
* It uses the stock ESP32-C3 board (`esp32-c3-devkitm-1`) with `-D ARDUINO_FIOT02`. The library's `_settings.h` then sets the board's I2C pins, sensor rail, battery sense, status LED and RS485 pins, so the env doesn't need to list them, and no custom variant is needed.
* An earlier version used a custom variant (`frugal_iot_v02`); that is no longer needed.
* V0.3 is env `fiot03`, in `platformio.ini` in frugal-iot-demo and the library example `blinken`. It uses the stock ESP32-S3 board (`esp32-s3-devkitc-1`, set to the module's 4 MB) with `-D ARDUINO_FIOT03`, which sets the pins above, the radio's included, and turns on LoRaMesher. Tested on the first board with the `blinken` example as a LoRa node. For the Arduino IDE settings see [Arduino IDE hints](https://github.com/mitra42/frugal-iot/wiki/Development-%E2%80%90-Arduino-IDE-hints#frugal-iot-lora-board-v03).

Copy this into your `platformio.ini`, below the other envs (it uses the `[common]` section from the examples):

```ini
; Frugal-IoT sensor board V0.2 - https://github.com/mitra42/frugal-iot-hw-sensor
[env:fiot02]
platform = ${common.platform_esp32}
board = esp32-c3-devkitm-1 ; generic C3, 4 MB = the ESP32-C3-WROOM-02U-N4 module
board_build.partitions = min_spiffs.csv
build_flags =
    ${common.build_flags}
    '-D SYSTEM_OTA_SUFFIX="fiot02"'
    -D ARDUINO_FIOT02 ; this board - pins are in the library's _settings.h
    -D ARDUINO_USB_MODE=1 ; native USB on the USB-C, no USB-UART chip
    -D ARDUINO_USB_CDC_ON_BOOT=1 ; Serial = USB
    ; Sensor inputs - only the ones you have connected:
    ;-D SENSOR_DS18B20_PIN=0 ; SENS1, J2 pin 6, 4.7k pull-up fitted
    ;-D SENSOR_SOIL_PIN=1 ; SENS2, J2 pin 9, 100nF filter fitted
    ;-D SENSOR_SOILMODBUS_WANT ; RS485 soil probe on J3 pins 2 (A) / 3 (B)
```

* Any pin the library sets can be overridden with a `-D` in the env, e.g. `-D SENSOR_BATTERY_NONE` if no cell is fitted.
* Select `fiot02` in the PlatformIO toolbar. 
* Debug flags go in `platformio-local.ini`, and the enrolment secret in `platformio-secrets-local.ini` - copy them from the library's `templates/`.
### Using with Arduino

1. **Tools > Manage Libraries**, install **Frugal-IoT**, and choose **Install All** when it asks about dependencies.
2. **Tools > Board > Boards Manager**, install **esp32** by Espressif Systems.
3. Open an example that supports the board - **File > Examples > Frugal-IoT > sht**, **blinken** or **agri** - then **File > Save As** to keep your own copy.
4. **Tools > Board > esp32 > ESP32C3 Dev Module**.
5. **Tools > USB CDC On Boot > Enabled**. Without it the Serial Monitor stays empty; the build stops with an error saying so.
6. **Tools > Partition Scheme > Minimal SPIFFS**.
7. Upload. If the port doesn't appear, hold BOOT while plugging in the USB-C, then upload again.

#### Defining the board variable

The Arduino IDE doesn't read `platformio.ini`. Instead each example has a generated `platform.h` with one block per board, and the block is chosen by the board picked under **Tools > Board**. Several boards are "ESP32C3 Dev Module", so:

* In `sht` and `blinken`, V0.2 is the only ESP32C3 Dev Module board, so picking it is enough.
* In `agri`, ESP32C3 Dev Module is shared with another board. Create a file `build_opt.h` beside `agri.ino` containing the single line `-DFIOT02`. This is a compiler flag, not a `#define`.

Writing `#define ARDUINO_FIOT02` in the `.ino` does **not** work: the library's own files don't see it, so they would use the wrong pins. For your own sketch, either:

* copy the `[env:fiot02]` block above into the sketch's `platformio.ini` and re-run the library's `scripts/generate_platform_h.py` to make `platform.h`, or
* copy the `fiot02` block from an example's `platform.h` into a `platform.h` beside your `.ino`.
