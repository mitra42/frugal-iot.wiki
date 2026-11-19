# Getting Started

Flash an example onto a board, connect it to WiFi, and see it on the dashboard. The steps are the same for every example; the notes below use the temperature and humidity sensor, `sht`.

### 1. Pick an example

* Each folder in [examples](https://github.com/mitra42/frugal-iot/tree/main/examples) is a complete sketch with its own `platformio.ini`. Its README lists the boards it supports.
* The [How To](https://github.com/mitra42/frugal-iot/wiki/How-to-...#build-a-) build guides say which example each one uses, and how to wire it.

### 2. Flash it

Three ways - pick one.

#### From the dashboard - nothing to install
Only for firmware an admin has already uploaded, and only from Chrome, Edge or Opera on a laptop.

* Log into the [dashboard](https://frugaliot.naturalinnovation.org/), select your organization, and click `⚙`.
* In the `OTA` section, click `⚡` beside the file for your example and board, e.g. `sht_s2_mini`.
  * No `⚡`? Ask an admin for the `OTAFLASH` permission.
* Plug the board into USB, click `Connect board`, then `Flash`. The board resets and shows its output.

#### PlatformIO - recommended
* Install VS Code and PlatformIO, e.g. [this tutorial](https://randomnerdtutorials.com/vs-code-pioarduino-ide-esp32/). Install PlatformIO *or* pioarduino, not both.
* Copy the example folder, e.g. `examples/sht`, from a download or clone of [frugal-iot](https://github.com/mitra42/frugal-iot) to wherever you keep projects.
* PlatformIO Home 🏠 (bottom left) → `Open Project` → that folder. The first open installs libraries and takes a while.
* In the bottom bar, pick your board's environment (the table in the example's README), and the port (plug icon in the middle - not the one on the left).
  * Not sure which port? Unplug and replug the board and watch which one disappears.
* `→` (bottom left) builds and flashes. The left-most plug icon opens the Serial Monitor.

#### Arduino IDE
* Follow the steps in the example's README, e.g. [examples/sht](https://github.com/mitra42/frugal-iot/tree/main/examples/sht). It also covers the usual Arduino problems.
* Serial Monitor at 115200 baud. More in [Arduino IDE hints](https://github.com/mitra42/frugal-iot/wiki/Development-%E2%80%90-Arduino-IDE-hints).

### 3. Connect it to WiFi

The board starts its own WiFi network, named after the example, e.g. `sht 1a2b3c`.

* On a phone or laptop, join that network. A setup page opens - this can take a minute, especially on iPhone. If not, browse to `http://192.168.4.1`.

![Captive Portal](https://github.com/user-attachments/assets/1061b7d7-7eec-4e78-9fc1-082c86a308f9)
* Pick your WiFi and enter its password.
* Project: leave it as `developers` unless you have [your own project](https://github.com/mitra42/frugal-iot/wiki/How-to-...#adding-a-project).
* Give the device a short name and a description, and `SAVE`.

### 4. See it on the dashboard

* On your normal WiFi, open [frugaliot.naturalinnovation.org](https://frugaliot.naturalinnovation.org/) and choose `Dashboard`.

<img width="513" height="450" alt="image" src="https://github.com/user-attachments/assets/0c7778d9-8cdf-47dd-a81f-0731e9eff9de" />

* `Register` (organization `dev`, unless you have your own), then `Login`.
* Select the organization and project. A new node appears once an admin approves it on the `Nodes` card - or straight away if it was built with an [enrolment secret](#next-steps).

<img width="489" height="669" alt="image" src="https://github.com/user-attachments/assets/890cde04-83c7-4810-8211-ee2d1da99624" />

* Click a graph icon to see a graph.

<img width="501" height="209" alt="image" src="https://github.com/user-attachments/assets/d4215aef-7187-4f5a-8edd-f588c2238e1e" />

* After a day, `⬅︎` steps back a day at a time.

<img width="506" height="224" alt="image" src="https://github.com/user-attachments/assets/ea0107cc-e182-42e6-8801-d09264850ed2" />

#### Add it to your home screen

The dashboard works better as a web app than in the browser.

1 | 2 | 3 | 4 | 5 |
--|---|---|---|---|
<img width="144" height="316" alt="screenshot login" src="https://github.com/user-attachments/assets/7e5e731b-1bf7-4803-bdc1-c81ffc7d99bb" />|<img width="144" height="316" alt="screenshot dash" src="https://github.com/user-attachments/assets/67cf5a46-cb6e-4912-a2d1-79e4c7ebdaae" />|<img width="144" height="316" alt="screenshot share" src="https://github.com/user-attachments/assets/b138c88d-0000-47c1-bd35-de312ccfffbd" />|<img width="144" height="316" alt="screenshot share 2" src="https://github.com/user-attachments/assets/4c98b5ac-12e4-4f55-a921-883e6a04c2c0" />|<img width="144" height="316" alt="screenshot name" src="https://github.com/user-attachments/assets/c795e961-d5f1-4af6-972a-ad41602ac520" />|

* iPhone: open the dashboard and log in, then `...` → `Share` → `...` → `Add to Home Screen`, and name it.
* Android: should be similar - screenshots welcome.
* On a browser such as Chrome there is an "Install" icon in the address bar which save a copy.

### Next steps

These files go beside `platformio.ini` (or the `.ino` for Arduino IDE). Make them from the library's [templates](https://github.com/mitra42/frugal-iot/tree/main/templates); each template says how. They are never committed.

* **Debug messages** - `platformio-local.ini`: uncomment the `-D ..._DEBUG` flags you want, and set the serial port if you have several boards plugged in.
* **Enrolment secret** - `platformio-secrets-local.ini`, or `platform-secrets-local.h` for Arduino IDE: lets the node join your organization without an admin approving it. Get it, and the line naming your organization, from the dashboard: `⚙` → `Nodes` → `Enrolment secret`.
* **Your own project** - copy the example folder closest to what you want, keeping its `platformio.ini`, and edit the sketch. See [getting setup for development](https://github.com/mitra42/frugal-iot/wiki/Development-%E2%80%90-getting-setup).
* **Preset WiFi** - add a file `data/wifi.<network name>` containing the password, and upload it with `pio run -e <env> -t uploadfs`. It survives reflashing.

### If it does not work

* Won't build: download [`frugal_iot_doctor.py`](https://github.com/mitra42/frugal-iot/blob/main/scripts/frugal_iot_doctor.py) and run `python3 frugal_iot_doctor.py` in the project folder. Paste its output when asking for help.
* New `S2 mini` won't flash: hold the `0` button (not `rst`) while plugging in USB. Only needed the first time.
* Still stuck: [open an issue on GitHub](https://github.com/mitra42/frugal-iot/issues/new) (free account needed).
