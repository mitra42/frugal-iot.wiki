# Pins usage on various boards

Which pins to use on which dev boards is an inexact science. A lot of the documentation easily available seems to be wrong, maybe auto-generated or something.

The recommendations below match our experience, we welcome additions and corrections.

Note that the pin number on the board and for pin selects differ in most board and is shown e.g `D6/12` to mean `D6` is a constant that points to pin 12 on the board. 

#### Lolin D1 mini, D1 mini pro etc (not `D1`)

The pins on all the D1 range are supposedly the same. I have not found significant differences.

See .platformio/packages/framework-arduinoespressif8266/variants/d1_mini/pins_arduino.h

* The only analog pin is A0/3
* On at least one board this is bridged to the battery voltage (the Green D1 mini pro V2) via solder pads. 
* Safe appear to be D0/16 D5/14 D6/12 D7/13 D4/2
D8/15 boot fails if this pulled high
I2C is SCL=D1/5 SDA=D2/4 

Lolin pages for [D1 Mini](https://www.wemos.cc/en/latest/d1/d1_mini.html) [D1 Mini Pro (V2 Green)](https://www.wemos.cc/en/latest/d1/d1_mini_pro.html)

#### Lolin C3 Pico (and C3 Mini)

.platformio/packages/framework-arduinoespressif32/variants/lolin_c3_mini/pins_arduino.h

* Analog or Digital I/O on A0..A5/0..5
* Digital only 7..10
* Note A3 is solder bridged to battery voltage check
* I2C: SCL=10 SDA=8
* SPI is SCK=2 MISO=3 MOSI=4 SS=5 so clashes with the GPIO Analog/Digital
* LED = 7 and is multicolor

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

[Lolin official S2 mini page](https://www.wemos.cc/en/latest/s2/s2_mini.html) and [schematic](https://www.wemos.cc/en/latest/_static/files/sch_s2_mini_v1.0.0.pdf)
These two sources are not in agreement, so I'm going from the schematic.
[Letscontrolit](https://www.letscontrolit.com/forum/viewtopic.php?t=9759)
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

Note Pinouts online for this are in some cases wrong ... 

[Artronshops pinout](https://dl.artronshop.co.th/ESP32-C3%20SuperMini%20datasheet.pdf) looks correct except need to move SDA away from pin 8.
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


#### TODO add more boards