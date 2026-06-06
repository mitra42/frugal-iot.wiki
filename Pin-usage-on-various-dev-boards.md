# Pins usage on various boards

TODO add pointers to pins files 
Which pins to use on which dev boards is an inexact science. A lot of the documentation easily available seems to be wrong, maybe auto-generated or something.

The recommendations below match our experience, we welcome additions and corrections.

Note that the pin number on the board and for pin selects differ in most board and is shown e.g `D6/12` to mean `D6` is a constant that points to pin 12 on the board. 

#### Lolin D1 mini, D1 mini pro etc (not `D1`)

See .platformio/packages/framework-arduinoespressif8266/variants/d1_mini/pins_arduino.h

* The only analog pin is A0/3
* On at least one board this is bridged to the battery voltage (the Green D1 mini pro V2) via solder pads. 
* Safe appear to be D0/16 D5/14 D6/12 D7/13 D4/2
D8/15 boot fails if this pulled high
I2C is SCL=D1/5 SDA=D2/4 

#### Lolin C3 Pico (and C3 Mini)

.platformio/packages/framework-arduinoespressif32/variants/lolin_c3_mini/pins_arduino.h

* Analog or Digital I/O on A0..A5/0..5
* Digital only 7..10
* Note A3 is solder bridged to battery voltage check
* I2C: SCL=10 SDA=8
* SPI is SCK=2 MISO=3 MOSI=4 SS=5 so clashes with the GPIO Analog/Digital
* LED = 7 and is multicolor

#### TODO add more boards - especially S2
