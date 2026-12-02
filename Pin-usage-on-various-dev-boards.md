# Pins usage on various boards

Which pins to use on which dev boards is an inexact science. A lot of the documentation easily available seems to be wrong, maybe auto-generated or something.

The recommendations below match our experience, we welcome additions and corrections.

Note that the pin number on the board and for pin selects differ in most board and is shown e.g `D6/12` to mean `D6` is a constant that points to pin 12 on the board. 

#### Deep sleep and pins

If a node deep-sleeps, "which pin" gets a second answer, because a pin that is driving something - a valve, a relay, a router's power - has to keep driving it while the chip is off. Each board section below has a **Deep sleep** bullet. Three separate questions hide behind it:

1. **Held during the sleep?** On the ESP32 family, yes for any output-capable pin, but only if the sketch calls both `gpio_hold_en(pin)` and `gpio_deep_sleep_hold_en()`. `gpio_hold_en` on its own is *not* enough for deep sleep, whatever the pin. On the ESP8266 there is no hold at all.
2. **Still held when it wakes?** This is the one that varies by pin. **RTC pads** keep their hold across the reset that ends deep sleep, until the sketch calls `gpio_hold_dis()` - so the output is never undriven. Every other pin is released the moment the chip wakes and floats for the couple of hundred milliseconds of boot before the sketch re-drives it. For a valve that is a visible glitch; for an LED nobody will notice.
3. **Can it wake the chip?** Only some pins, and which ones differs sharply between chips.

So "deep-sleep-safe" below means an RTC pad: safe to leave driving something across a sleep/wake cycle. Anything else is usable, it just blinks.

The RTC pad sets, for reference (these are from the IDF's `soc_caps.h` and `rtc_io_channel.h`, not from a pinout diagram - several of the diagrams online get this wrong):

| Chip | RTC pads | Pin wake-up sources |
|---|---|---|
| ESP8266 | none - no hold of any kind | only the timer, and only with D0/16 wired to RST |
| ESP32 | 0, 2, 4, 12-15, 25-27, 32-39 (34-39 input only) | `ext0`/`ext1` on any RTC pad |
| ESP32-S2 | 0-21 | `ext0`/`ext1` on any RTC pad |
| ESP32-C3 | **none** - the C3 has no RTC IO mux at all | GPIO 0-5 only |

The C3 is the odd one: it *can* hold any pin through a sleep, but no pin survives the wake, so there is nothing to choose between them on this question.

#### Lolin D1 mini, D1 mini pro etc (not `D1`)

The pins on all the D1 range are supposedly the same. I have not found significant differences.

See .platformio/packages/framework-arduinoespressif8266/variants/d1_mini/pins_arduino.h

* The only analog pin is A0/3
* On at least one board this is bridged to the battery voltage (the Green D1 mini pro V2) via solder pads. 
* Safe appear to be D0/16 D5/14 D6/12 D7/13 D4/2
D8/15 boot fails if this pulled high
I2C is SCL=D1/5 SDA=D2/4 
* **Deep sleep:** nothing is held. The ESP8266 has no pad hold, so every output is released for the whole sleep and comes back at the pin's default. Anything that must stay switched needs an external latch, or a relay that holds its own state. Deep sleep also requires D0/16 wired to RST, which spends the one pin on that list you might otherwise have wanted.

Lolin pages for [D1 Mini](https://www.wemos.cc/en/latest/d1/d1_mini.html) [D1 Mini Pro (V2 Green)](https://www.wemos.cc/en/latest/d1/d1_mini_pro.html)

Board image for wiring diagrams: [Fritzing's D1 mini breadboard view](https://github.com/fritzing/fritzing-parts/blob/develop/svg/core/breadboard/WeMos-D1-mini-male-headers-above_breadboard.svg) (SVG, every pin labelled as on the board; Mike Causer, CC-BY-SA 3.0)

#### Lolin C3 Pico (and C3 Mini)

.platformio/packages/framework-arduinoespressif32/variants/lolin_c3_mini/pins_arduino.h

* Analog or Digital I/O on A0..A5/0..5
* Digital only 7..10
* Note A3 is solder bridged to battery voltage check
* I2C: SCL=10 SDA=8
* SPI is SCK=2 MISO=3 MOSI=4 SS=5 so clashes with the GPIO Analog/Digital
* LED = 7 and is multicolor
* **Deep sleep:** no pin is deep-sleep-safe - the C3 has no RTC pads - but any of them can be held through the sleep itself. Expect a brief float at every wake. To wake on a pin, it has to be one of 0..5.

[Lolin official C3 mini page](https://www.wemos.cc/en/latest/c3/c3_mini.html)
[Mischianti's mapping](https://mischianti.org/wemos-lolin-esp32-c3-mini-v2-1-high-resolution-pinout-and-specs/)

#### Lolin S2 Mini

This is my current favorite board, affordable and with lots of pins.  The boards are labeled by GPIO number which is the number I 
use below, rather than a pin number in board order. 
* Best for analog (ADC1) or digital are GPIO1..10
  * but GPIO7,9 may also used for SPI (which also uses 11 and possibly 12) (other docs say 38..41, not sure which are correct)
* also Digital but not analog on GPIO21,33..40
* ADC2 is shared with WiFi pins GPIO11..18, so better not to use them for ADC (might be usable for digital)
* DAC is on GPIO17 or GPIO18, note that GPIO18 has a 10k pullup. 
* I2C: SDA=33 SCL=35 (Other docs saying 13 & 14 are probably wrong)
* avoid TX=39 RX=37 
* GPIO15 is the LED so only use to move LED external. 
* **Deep sleep:** GPIO0..21 are RTC pads and are deep-sleep-safe - they stay driven right through the wake. GPIO33..40 are not: they hold during the sleep but drop at wake. This is worth knowing before assigning pins, because the natural instinct is to put valves and relays on the "digital only" pins to keep the analog ones free - which is exactly backwards if you deep-sleep. Put anything that must stay switched on GPIO0..21 and spend 33..40 on inputs and I2C. Also GPIO19/20 are the USB pads and cannot hold low across a wake whatever you do.

[Lolin official S2 mini page](https://www.wemos.cc/en/latest/s2/s2_mini.html) and [schematic](https://www.wemos.cc/en/latest/_static/files/sch_s2_mini_v1.0.0.pdf)
These two sources are not in agreement, so I'm going from the schematic.
[Letscontrolit](https://www.letscontrolit.com/forum/viewtopic.php?t=9759)
Fritzing breadboard part by Peter Van Epp (vanepp on the Fritzing forum), in [gpbenton/ESPNow-mqtt/doc](https://github.com/gpbenton/ESPNow-mqtt/tree/main/doc) (repo MIT; the part states no licence of its own). Its connector descriptions give the GPIO numbers; the drawing does not print them.
[espboards](https://www.espboards.dev/esp32/lolin-s2-mini/). 

#### Tenstar ESP32-C3 Supermini

This is a very small, cheap and simple board, 
* See the board definition used in the `agri` and `lcd_sht` examples.
* It only exposes 0..10, 20 and 21
* 2 and 9 are involved with boot - 9 can be used as an output, but avoid as input
* 8 is connected to the onboard LED, only really use if want to external the LED.
* Only 0..4 can be used for analog, so if need an extra Analog, move I2C to 5/6
* I2C is defined by defaults as 8 and 9, but that interferes with the LED and boot button. Typically I use
```
-D I2C_SDA=6
-D I2C_SCL=5
-D SENSOR_<name of sensor>_POWER3v3_PIN=7
```
* **Deep sleep:** as for any C3 - no pin is deep-sleep-safe, all of them can be held through the sleep, all of them float briefly at wake. A wake-on-pin has to be 0..5, which here also means avoiding 2 (boot).

Note Pinouts online for this are in some cases wrong ... 

[Artronshops pinout](https://dl.artronshop.co.th/ESP32-C3%20SuperMini%20datasheet.pdf) looks correct except need to move SDA away from pin 8.

Board image for wiring diagrams: [ESP32-C3 SuperMini breadboard view](https://github.com/Human-Frontier-Labs-Inc/human-frontier-labs-marketplace/blob/master/plugins/wiring-diagram/skills/wiring-diagram/parts/svg/esp32c3supermini.svg) (SVG of the front, by Peter Van Epp (vanepp) on the Fritzing forum, CC-BY-SA). The front only prints 5V, G, 3.3 and the corner pins 21 and 0 - the GPIO numbers are on the back - so a diagram has to add them beside the pins.


#### SONGXIN ESP32-C3 with 72x40 OLED 

<img width="30%" alt="ESP32 C3 with OLED" align="right" src="https://github.com/user-attachments/assets/f6fe8ced-29a5-47dd-82fc-6d8e6baf28d5" />

This is the smallest, cheapest board I know of with a display, albeit a tiny display.

It exposes the same GPIO's as the Supermini above, but on different pins, the rational for which pins to use is the same. 

The 72x40 OLED shares the I2C bus on GPIO SDA=5 & SCL=6. So its not quite clear what the SCL and SDA labels on the widely available pinout images are.

#### ESP32-C3-Zero

This board is similar to the ESP32-C3-Supermini, but not the same - it exposes more pins (9 on each side) and comes from multiple manufacturers with differences I'm not sure about. 

* It exposes GPIO 0..10, 18,19,20,21
* ADC1 is on GPIO 0..4, there is also ADC2/0 on pin 5, but I believe that is unusable on a C3 when WiFi is used.
* GPIO 2,8 and 9 are involved with boot (a huge waste IMHO) so these can't be held low during boot.
* SDA=8, SCL=9 is the default and probably a good choice since they should pull high. 
* 10 is the build in LED, so only use if externalizing that LED. (Note some docs erroneously say Pin 8)
* 18,19,20,21 are the USB and UART, so probably avoid them. 
* Which leaves probably. ...... I2C on 8, 9 and maybe 2 as the Vcc output to power it. 
* ADC on 0,1,3,4 (not 2 because if its low it could break a power cycle) 
* **Deep sleep:** again, no C3 pin is deep-sleep-safe. Wake-on-pin is 0..5, so in practice 0,1,3,4 - the same shortlist as the ADC, which is a real squeeze on this board if you want both.


#### Frugal IoT boards (sensor and LoRa)

The pinouts and GPIO assignments for our own boards are on [Using Frugal IoT Hardware](Using-Frugal-IoT-Hardware).

#### TODO add more boards
