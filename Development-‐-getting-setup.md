What you need depends on what you are doing:

* **Build an existing project**, e.g. a temperature sensor or a Sonoff - you don't need this page, see [Getting Started](https://github.com/mitra42/frugal-iot/wiki/Getting-Started).
* **Develop a node**, e.g. temperature, humidity, soil and pressure on one board - [below](#developing-a-node-or-the-library), with just the boards and sensors you are using.
* **Work on the library** - [below](#working-on-the-library-too), with a good range of boards.
* **Work on the server, logger or client** - [below](#developing-on-the-server-logger-and-client).

For tools, boards and sensors to buy, see [Tools and parts](https://github.com/mitra42/frugal-iot/wiki/Tools-and-parts).

### Developing a node or the library

Use PlatformIO - it is what Frugal IoT is developed and tested on. Arduino IDE is fine for flashing an existing example.

* Install VS Code and PlatformIO, e.g. [this tutorial](https://randomnerdtutorials.com/vs-code-pioarduino-ide-esp32/). Install PlatformIO *or* pioarduino, not both - they clash.
* Copy the example closest to what you want - the whole folder, including `platformio.ini` - and open it in PlatformIO, as in [Getting Started](https://github.com/mitra42/frugal-iot/wiki/Getting-Started#platformio---recommended).
  * Copying from a clone of [frugal-iot](https://github.com/mitra42/frugal-iot) is often easiest.
  * To use Arduino IDE as well, put it in `Documents/Arduino/`, with the folder and `.ino` named the same.
* Add `platformio-local.ini` (debug flags, serial port) and `platformio-secrets-local.ini` (enrolment secret) from the library's [templates](https://github.com/mitra42/frugal-iot/tree/main/templates) - see [Next steps](https://github.com/mitra42/frugal-iot/wiki/Getting-Started#next-steps).
* Optional: preset WiFi in `data/` - a file `wifi.My Home` containing `foobar` joins `My Home` with password `foobar`. Upload with `pio run -e <env> -t uploadfs`; it survives reflashing.

#### Working on the library too

Clone the library into the project's `lib`. It then overrides the copy PlatformIO downloads - keep the `Frugal-IoT` line in `lib_deps`.
```
cd YourProject
mkdir -p lib && cd lib
git clone https://github.com/mitra42/frugal-iot Frugal-IoT
```

#### Project layout

```
YourProject
  data/wifi.My Home             preset WiFi, uploaded with uploadfs
  lib/Frugal-IoT/               only if working on the library
    examples/sht/               an example - platformio.ini, sht.ino, README.md
    src/                        library source - see CLAUDE.md and File structure
    templates/                  templates for the *-local files
    library.json                version, for PlatformIO - update when releasing
    library.properties          version, for Arduino IDE - update when releasing
  yourproject.ino               your sketch
  control_foo.cpp               any extra files
  platformio.ini                from the example, edited for your project
  platformio-local.ini          your debug flags - not committed
  platformio-secrets-local.ini  enrolment secret - not committed
```

The library source is described in its [CLAUDE.md](https://github.com/mitra42/frugal-iot/blob/main/CLAUDE.md) and [File structure](https://github.com/mitra42/frugal-iot/wiki/File-structure).

### Developing on the server, logger and client

You need a local server to develop the client. Clone all three side by side, and link the client and logger into the server:
```
git clone https://github.com/mitra42/frugal-iot-server
git clone https://github.com/mitra42/frugal-iot-client
git clone https://github.com/mitra42/frugal-iot-logger
cd frugal-iot-server
npm install
scripts/init.zsh                   # creates the database and directories
cd ../frugal-iot-client && npm install && npm link
cd ../frugal-iot-logger && npm install && npm link
cd ../frugal-iot-server && npm link frugal-iot-client frugal-iot-logger   # both in one command
ls -l node_modules/frugal-iot-*    # should point at your checkouts
node frugal-iot-server.js
```

* A later `npm install` or `npm update` replaces the links with published packages, and your changes seem to have no effect - re-run the last `npm link`.
* In VS Code: `Run` → `Add Configuration` → `Node launch`, pointing at `frugal-iot-server.js`.
* The local server uses the broker at `frugaliot.naturalinnovation.org` (`config.d/mqtt.yaml`).
* Releasing the server: see "Before publishing" in its [README](https://github.com/mitra42/frugal-iot-server#before-publishing).

#### Developing on the client

* Open `http://localhost:8080`, preferably in Chrome. Developer Tools → Console shows MQTT messages and errors.
* `Register` and `Login` - this is on your local server. Use the same username and password as on `frugaliot.naturalinnovation.org` so permissions work.
* Reload the page to see changes to client files.

### Contributing your work back

* Fork the repo on GitHub, e.g. `https://github.com/mitra42/frugal-iot-client` → `Fork` (free account needed).
* Point your clone at your fork:
```
git remote rename origin upstream
git remote add origin https://github.com/YOUR-USERNAME/frugal-iot-client.git
```
* Commit and push:
```
git add .
git commit -m "Short description of change"
git push -u origin main
```
* On your fork's page, `Contribute` opens a pull request for an admin to accept.
