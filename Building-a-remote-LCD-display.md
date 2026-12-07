# Building a remote LCD display

<img width="320" height="135" alt="IMG_0558" src="https://github.com/user-attachments/assets/2cf418cf-ab11-4499-ab46-02e373df6811" />

This page describes how to build a remote LCD display using the Frugal-IoT system. The display connects over WiFi/MQTT and can show sensor readings or messages from elsewhere on the network.
### Construction

Total time to build this is probably an hour the first time, or 5-10 minutes per item if building multiple.

#### Prerequisites (tools)

* PlatformIO or Arduino IDE and basic understanding of using it. Though I will provide instructions they may not be suitable for total beginners.
* Minimal soldering required — 4 jumper wires have to be soldered to the dev board.
* Multimeter — optional, useful for troubleshooting power issues.

#### Components

![[IMG_0838.jpeg|width=300px]]

| Item                                                              | Cost                                                            | Notes                                                                     |
| ----------------------------------------------------------------- | --------------------------------------------------------------- | ------------------------------------------------------------------------- |
| LCD 1602 with I2C backpack                                        | [~€1.50](https://www.aliexpress.com/item/1005006100081942.html) | The I2C backpack is essential — it reduces wiring from 16 pins to 4.      |
| Tenstar C3 Supermini dev board                                    | [~€2.00](https://www.aliexpress.com/item/1005006211660074.html) | Compact ESP32-C3 board; any similar ESP32 board should work.              |
| Jumper wires (female-female) or anything with 2.4mm female header | [~€1.00](https://www.aliexpress.com/item/1005010249025806.html) | You need 4 wires, could be soldered, or anything with 2.4mm female header |
| Small piece of heat shrink (big enough for the dev board)         | 0                                                               | Protects the dev board from shorts                                        |
| 1 zip tie                                                         | 0                                                               | Secures dev board to LCD                                                  |
Note: all prices are approximate; there may be better sources for the same or equivalent items.
#### Tools
* Soldering iron - to solder wires to dev board
* Pliers - to strip wires
* Hot air gun, or hair dryer, or even the soldering iron, to heat shrink

#### Wiring

The LCD I2C backpack uses the I2C protocol, which requires only 4 connections:

| LCD (I2C backpack) | C3 Supermini |
|---------------------|--------------|
| VCC | 5V (or 3.3V — see note) |
| GND | GND |
| SDA | 4 |
| SCL | 5 |

Note that on a Supermini, the default pins for I2C are SDA=8 SCL=9 but pin 8 conflicts with the LED so the pins need defining in platformio.ini 
```
    -D I2C_SDA=4
    -D I2C_SCL=5
```

If you use a different board, see [Pin Usage on various dev boards](https://github.com/mitra42/frugal-iot/wiki/Pin-usage-on-various-dev-boards) for pointers as to which pins to use. 

**Note on voltage:** The 1602 LCD backlight works best at 5V, but the I2C logic runs at 3.3V. On the C3 Supermini, use the 5V pin if available via USB power; the I2C lines should be fine at 3.3V logic, BUT I have seen problems that might have been caused by using 5V and my current version uses 3.3V.

<img width="320" height="128" alt="IMG_0559" src="https://github.com/user-attachments/assets/90981a84-78aa-4ed3-a080-4956c331ca6a" />


### Enclosure

The LCD modules are designed to be bolted behind a face-plate, so I am not suggesting an enclosure for this. To stop any potential shorts between the dev board and the back of the LCD panel, I've enclosed the dev board in some heat shrink sleeving, which I'll shrink to finalize the project. 

### Programming

Follow the instructions at [Getting Started](https://github.com/mitra42/frugal-iot/wiki/Getting-Started) to set it up.

The example is [`examples/lcd_ht`](https://github.com/mitra42/frugal-iot/tree/main/examples/lcd_ht).

Check the pin definitions in its `platformio.ini` match the pins where you have connected your display.

### Connecting to a sensor

The default `lcd_ht.ino` connects to one of my sensors, but you can connect it to anything. Open up the [dashboard](https://frugaliot.naturalinnovation.org), register if you have not already done so, then look in the `dev` organization and `dev` project and you should find your device. Click the dropdown and it will let you pick a pair of sensors to connect to. 

### Troubleshooting

* **Blank display (backlight on):** The I2C address may differ from the default. Common addresses are `0x27` and `0x3F`. If you define `ACTUATOR_LCD_DEBUG` in platformio.ini then it will use an I2C scanner sketch to find the device. 
* **No backlight at all:** Check VCC and GND connections; verify the board is powered.
* **Backlight but no, or just garbled characters:** Usually a contrast issue — adjust the small potentiometer on the I2C backpack with a small screwdriver. Note that some lower quality boards do not seem to allow adjusting as far as you would like. 
* **Display not updating:** Check MQTT broker connectivity and that the topic the display subscribes to matches what is being published.

Compile with `-D ACTUATOR_LCD_DEBUG` in PlatformIO for additional serial output to help diagnose issues.

### Getting help

If you get stuck — please [open an issue on GitHub](https://www.github.com/mitra42/frugal-iot/issues/new). You will need an free account to do so.
