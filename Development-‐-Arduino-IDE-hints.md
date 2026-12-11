# Hints for developers using Arduino IDE 

Firstly, of course, you really should be making the move to Platform IO rather than Arduino IDE. Frugal IoT is developed and tested on Platform IO, and, as far as I know, all the contributing developers are using it.  Most of us feel like going back to Arduino IDE would be tying one hand behind our backs! 

 But .... here are some hints for those still on Arduino IDE.

Please note, I'm a Mac user, and do not have access to a Windows or Linux box to test.  I welcome additions to these docs to cover those cases.

#### Add the Frugal-IoT library

Go the Library Manager, and search for Frugal-IoT, make sure it is installed, and/or Updated. 

#### LoRa boards: LoRaMesher and RadioLib

Installing Frugal-IoT also installs LoRaMesher (2.0.0 or later), which LoRa boards use. LoRaMesher in turn installs RadioLib.

LoRaMesher 2.0.0 needs RadioLib 7.x: it does not compile against RadioLib 8, whose API changed. If a LoRa sketch fails with `'class SX1278' has no member named 'setPacketReceivedAction'`, RadioLib 8 is installed. In the Library Manager, search for RadioLib and pick 7.8.1 from its version list. LoRaMesher releases after 2.0.0 ask for 7.x themselves, so the Library Manager picks the right version.

LoRaMesher runs on ESP32 only.

#### Install the ESP32 and ESP8266 boards. 

Depending on which boards you are using, you need the `ESP32` by `Espressif` and/or `ESP8266` by `ESP8266 community`

These SHOULD be in the `Boards Manager` already, if not then go to (on Mac) `Arduino IDE`-> `Settings` -> `Additional boards manager` and add `http://arduino.esp8266.com/stable/package_esp8266com_index.json,https://espressif.github.io/arduino-esp32/package_esp32_index.json` then try again. 

#### Problems with installing or updating board files.

There is a bug in Arduino where it times out in a short time, which will most likely trigger unless you are on a really fast internet connection. For some reason Arduino developers are unkeen to fix this, and the workaround is posted [here](https://forum.arduino.cc/t/downloading-esp32-3-3-5-fails/1420739/6) look for comment #7.  Editing the `arduino-cli.yaml` as suggested worked for me. 

#### Partitions

If compiling gives "text section exceeds available space in board"

Your board's default flash layout does not leave enough room for this sketch. Two steps:

Sketch > Show Sketch Folder, and rename min_spiffs.csv to partitions.csv.
Tools > Partition Scheme > choose "No OTA (2MB APP/2MB SPIFFS)".
Compile again and it will fit.

Despite that menu option's name, over-the-air updates still work. Step 1 is what sets the real flash layout, and it keeps both OTA slots. The menu choice only raises the size limit the IDE checks your sketch against — every other option on these boards caps it too low to allow a sketch this size, even though it fits.

Shortcut: if your board's Partition Scheme menu already lists "Minimal SPIFFS (1.9MB APP with OTA/128KB SPIFFS)", select that and skip step 1.

If you never see the error, do nothing — boards with more flash (such as the 8 MB Heltec V3) have room with their default settings.

#### Frugal-IoT LoRa board V0.3

There is no Arduino board definition for it; it uses the generic ESP32-S3 one. In the Tools menu:

* Board: **ESP32S3 Dev Module**
* USB CDC On Boot: **Enabled** - otherwise nothing appears on the Serial Monitor
* Flash Size: **4MB (32Mb)**
* Partition Scheme: **Minimal SPIFFS (1.9MB APP with OTA/128KB SPIFFS)**

The example's `platform.h` adds `ARDUINO_FIOT03` for this board, which sets the board's pins, the radio's included. Tested by compiling `blinken`; it has not been flashed from the Arduino IDE.

#### platform.h

Arduino doesn't, unlike modern dev environments, have global #defines, which are widely used to control Frugal-IoT compilation in `platformio`.

`_settings.h` includes (for Arduino only) `platform.h`

`platform.h` is automatically built by `scripts/generate_platform_h` from `platformio.ini`. This is typically done during the release process, but you can run it manually from within your Sketch directory. 
It follows `build_unflags` as PlatformIO does, so a `-D` removed from a board's environment there (for example `SYSTEM_ESPNOW_WANT`, which is ESP32 only, on the ESP8266 boards) is left out of that board's section of `platform.h` - and so is a commented-out `;-D` it removes, such as `SYSTEM_WIFI_LR_WANT` on ESP8266, which would otherwise appear there as a switch that board cannot use.

Since these files are auto-generated, they will mostly not be tested on Arduino. Feel free to raise a [new issue](https://github.com/mitra42/frugal-iot/issues/new) if you run into problems. 

The exact definitions loaded from `platform.h` are determined by the board you select. 

A few of the examples have multiple versions for the same board. The Arduino IDE only knows boards, so the first of them is what you get by picking the board; the others are selected by defining the macro named in the example's README (the `[env:]` name in capitals) for the whole build - on ESP32 as `-DNAME` in a `build_opt.h` beside the `.ino`, on ESP8266 as `#define NAME` at the top of the `.ino.globals.h` file. 
