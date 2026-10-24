# Frugal IoT - OTA - Over The Air Updates 

OTA (Over The Air Updates) is when a node does an automatic update.

In practice this means its possible to keep a network of deployed devices up to date with any changes made. 

Appropriate controls are in place so that an Organization can control which of its developers can push code that triggers an OTA.

#### Contents
* [From the device's perspective](https://github.com/mitra42/frugal-iot/wiki/OTA-%E2%80%90-Over-The-Air-Update#from-the-devices-perspective)
* [From the developer's perspective](https://github.com/mitra42/frugal-iot/wiki/OTA-%E2%80%90-Over-The-Air-Update#from-the-developers-perspective)
* [Behind the scenes](https://github.com/mitra42/frugal-iot/wiki/OTA-%E2%80%90-Over-The-Air-Update#behind-the-scenes)

## From the device's perspective

<img width="33%" align="right" alt="UX showing otakey" src="https://github.com/user-attachments/assets/7de51baf-a21e-4429-ae0a-ffcd70efde74" />

Each device has a unique Node id, e.g. `esp8266-fb94bb` that comes from the board manufacturer. 

Each device also has an OTA key, which is a combination of its `SYSTEM_OTA_SUFFIX` (e.g. "sht" for the SHT based boards) and its `SYSTEM_OTA_PREFIX` which is usually the dev board used (either the `board` or `variant`).

You can see both of these on the UX on the back-side of the devices card (click the card once to expand it, and then the gear icon `⚙`)

During startup, and then again periodically (once an hour by default), the device checks with the server. 
If the version of software the device is running is not the same as that on the server, then the device downloads a new version and restarts.

These parameters are configurable (with care) in `platformio.ini`:

* OTA_SERVER_MS: defaults to 3600000 which is 1 hour (60 * 60 * 1000 milliseconds)
* OTA_SERVER_PATH: defaults to `https://frugaliot.naturalinnovation.org/ota_update/` which you should only change if you have your own OTA server or clone of `frugal-iot-server`

#### Exceptions

* Some significantly older devices (like the Sonoff basic R2) are based on the `ESP8285` chip, which doesn't have enough memory to do an OTA. The Sonoff basic R4 auto-updates like anything else and is recommended.
* Devices connecting via the LoRa mesh cannot OTA, LoRa is not high enough bandwidth. They will however update if/when they are connected to a WiFi when they attempt to OTA.

## From the Developer's perspective.

#### Building the file

* On PlatformIO the build happens as normal, 
* On Arduino IDE, use `Sketch -> Export Compiled Binary`

#### Permissions = OTAADMIN

<img width="33%" align="right" alt="OTA tab" src="https://github.com/user-attachments/assets/4e2fde7d-714c-4e66-8135-4a03d3863d0b" />

The developer needs to have OTAADMIN priviliges. An admin can set that up on the [`Admin` tab](https://frugaliot.naturalinnovation.org/dashboard/admin.html) _(Currently only Mitra can do this)_

#### Which nodes get the files.

On the `OTA` tab, you can choose to update (by default) to all projects, or you can just upload to devices at one project.

The file can be pointed at all nodes with a specific OTA Key, or for just one device (see the UX image for how to get either of these).

#### Choosing the file

**On PlatformIO**: The file is typically in `<project>/.pio/build/<your board>/firmware.bin`, however on some platforms (e.g. Macs) this is hidden because `.pio` starts with a `.`. I found the easiest way to find these was to setup an Alias on my desktop to `<project>/.pio/build`.

**On Arduino IDE**: The file is typically in `<project>/build/<your board>/frugal-iot.ino.bin`.

#### Administering uploads

Once the file is uploaded, within an hour, all active nodes should have downloaded it. If you have physical access, you can speed this up by power-cycling them. 

On the `OTA` tab, you can see a list of currently available files. 

**Warning**: Its tricky to combine updates via a USB cord, and OTA.  If you flash from your laptop, and there is also an older OTA file then the device will download the old file and update. There are two ways to do this ....
1: Delete the existing OTA file from the `OTA` tab, so neither the device (nor any others in the field with that ota_key) will self-update.
2: Upload each version of your new code to the `OTA` tab, directed at the specific node-id.
3: In your `platformio.ini` set `-D SYSTEM_OTA_PAUSE`, a device flashed with this code will not self-update. BUT make sure to flash a version without this flag before installing, otherwise it will never self-update.

**Warning** If you muck up - for example uploading a file with the wrong SYSTEM_OTA_SUFFIX or something like that, the devices are quite capable of updating to that version and no-longer updating correctly. The best way out of this is either a: flash from the USB. or b: upload a file for the specific Node Id. 

## Behind the scenes

This section is for people who want to develop code related to OTA.

There are a number of pieces of code involved - in the Node; the Server (facing the Node); the Server (facing the client); the Client; 

#### Node

The node code is in `system_ota`. It uses two available libraries (for ESP8266 and ESP32). Both use `https` but the ESP8266 library is more primitive and does not check certificates etc.  

A query is formed to e.g. `https://frugaliot.naturalinnovation.org/ota_update/dev/lotus/esp32-1234/sht_lolinc3`. That query also includes a version number (currently unused) and the MD5 of the currently running software. 

The Update library handles the server respond, and when new software is offered it downloads to the other disk partition (there are two identically sized) and then reboots into that partition.

#### Server (node facing)

The server checks in a series of directories, all under `ota/`. These include (using the example above): 
* `/dev/+/esp32-1234/` (directed at the node itself)
* `/dev/lotus/sht_lolinc3` (this kind of device, at this project)
* `/dev/+/sht_lolinc3` (this kind of device, anywhere in the org)

The server either returns the file, or a 304 if there are no matching files, or no update is required (because the MD5 matches).

#### Server (client facing)

The server provides support to the client admin process at
* `/ota_list/:org` - list OTA files
* `/ota_delete/:org/*remainingpath` - delete OTA files
* `POST /ota_update` - add OTA files

All of these require the user has OTAUPDATE permissions. 

#### Client (administration)

Client administration happens in `admin.js` under the `OTA` section. 

A form is presented for composing the information for a `POST /ota_update` and a list of files is presented, and these can be deleted.

