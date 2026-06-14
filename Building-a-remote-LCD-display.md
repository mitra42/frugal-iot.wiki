DRAFTING

# Building a remote LCD display

This page describes how to build a remote LCD display using the Frugal-IoT system. The display connects over WiFi/MQTT and can show sensor readings or messages from elsewhere on the network.

<!-- TODO: Add photo of completed display here -->

### Construction

#### Prerequisites (tools)

* PlatformIO or Arduino IDE and basic understanding of using it. Though I will provide instructions they may not be suitable for total beginners.
* Minimal soldering required — 4 jumper wires have to be soldered to the dev board.
* Multimeter — optional, useful for troubleshooting power issues.

#### Components

Item | Cost | Notes
-----|------|------
LCD 1602 with I2C backpack | [~€1.50](https://www.aliexpress.com/item/1005006100081942.html) | The I2C backpack is essential — it reduces wiring from 16 pins to 4.
Tenstar C3 Supermini dev board | [~€2.00](https://www.aliexpress.com/item/1005006211660074.html) | Compact ESP32-C3 board; any similar ESP32 board should work.
Jumper wires (female-female) | [~€1.00](https://www.aliexpress.com/item/1005010249025806.html) | You need 4 wires.

Note: all prices are approximate; there may be better sources for the same or equivalent items.

#### Wiring

The LCD I2C backpack uses the I2C protocol, which requires only 4 connections:

| LCD (I2C backpack) | C3 Supermini |
|---------------------|--------------|
| VCC | 5V (or 3.3V — see note) |
| GND | GND |
| SDA | GPIO8 (default SDA) |
| SCL | GPIO9 (default SCL) |

> **Note on voltage:** The 1602 LCD backlight works best at 5V, but the I2C logic runs at 3.3V. On the C3 Supermini, use the 5V pin if available via USB power; the I2C lines should be fine at 3.3V logic. If using a different dev board, check pin definitions and update `main.cpp` or `platformio.ini` accordingly.

You can use other I2C pin combinations, but if so you'll need to define `LCD_SDA_PIN` and `LCD_SCL_PIN` in either `platformio.ini` or `main.cpp`.

There is no enclosure specified for this build. <!-- TODO: Suggest an enclosure if one is identified later -->

<!-- TODO: Add wiring photo here -->

### Programming

Follow the instructions at [Programming and Configuring a Device on PlatformIO or Arduino IDE](https://github.com/mitra42/frugal-iot/wiki/Programming-and-configuring-a-device-on-PlatformIO-or-ArduinoIDE) to set it up.

The example to use for this display is `examples/lcd_i2c`.

Check the pin definitions in `examples/lcd_i2c/main.cpp` and `platformio.ini` match the pins where you have connected your display.

### Troubleshooting

* **Blank display (backlight on):** The I2C address may differ from the default. Common addresses are `0x27` and `0x3F`. Use an I2C scanner sketch to find yours and set it in the configuration.
* **No backlight at all:** Check VCC and GND connections; verify the board is powered.
* **Garbled characters:** Usually a contrast issue — adjust the small potentiometer on the I2C backpack with a small screwdriver.
* **Display not updating:** Check MQTT broker connectivity and that the topic the display subscribes to matches what is being published.

Compile with `-DSENSOR_LCD_DEBUG` in PlatformIO for additional serial output to help diagnose issues.

### Getting help

If you get stuck — please [open an issue on GitHub](https://www.github.com/mitra42/frugal-iot/issues/new). You will need an account, but it's free.
