NOTE VERY INCOMPLETE, BUT STILL USEFULL, WORK IN PROGRESS TILL THIS NOTE REMOVED

This is essentially a flow-chart for stepping through problems, currently focused on the server.
It is also a way to test things are operating as expected. 

Note: If you are running your own server substitute your domain address for “frugaliot.naturalinnovation.org”

Note: The system is under continuous development, steps may not always work exactly as described. Corrections welcome ! 

### Diagnosing the server

* New window on browser
* Open browser console 
	* On Chrome (including in the PWA) this is: View->Developer Tools -> Console
* errors other than as noted below could be an indication of some problem other than those identified below.

* Access frugaliot.naturalinnovation.org
  * Refresh page 
    * Doesn’t reload -> [server is down](#server-is-down)
* Go to Dashboard
  * Expect yellow errors from `contentscript.js`, these aren't ours
* Log in
* Select "dev - Developers" then "lotus ponds"
  * You are now viewing devices at Mitra's place, and there is almost certainly going to be one working. 
  * Error: mqtt.esm.js:8 WebSocket connection to 'wss://frugaliot.naturalinnovation.org/wss -> [Mosquito down](#mosquito-is-down)
  * Expect to see a map, if not then click the green and blue map icon at top left.
  * Expect to see a wall of cards some open, some closed
	  * the UI remembers which ones you viewed open
	  * Notice at the bottom of cards it tells you how recent it was seened. 
	  * If the server has been recently restarted, it will only show devices that have been awake and connected since the restart. 
* In the console, 
	* Expect to see MQTT console messages e.g. `Received dev/lotus   esp32-242fd2`
  * If not then unsure what is going on.
  * ![[Pasted image 20261208093123.png]]


<!--
#### Diagnosing Firebase
* Switch "Organization" to Varta and Project to "Developers" 
* Expect to see one device grey - it only reports intermittently
* check the dropdown next to the name and expect a time for last contact within about 30 minutes
  * If the device time is more than about 30 minutes prior then the device is most likely offline ... so not useful to test Firebase
  * Note the Node ID which is needed for next step
* On separate tab go to [Firebase Console](https://console.firebase.google.com/u/0/project/varta-gdt/overview?pli=1)
  * This requires a login, but should autologin if you've accessed previously.
* Access "Realtime Database"
* Nodes -> Node ID recorded above -> Latest
* Copy the timestring and check what that is locally e.g. if date is `17674260123456`
  * If you have NodeJS installed its `new Date(17674260123456)).toLocaleString();`
  * Or in chrome URL bat (not Firefox, and not in the Google search) this is `javascript:(new Date(17674260123456)).toLocaleString();`
  * If this time is old then Firebase is not getting new data.

probably have to be superuser for these steps
* Log into Linux on the server 
  * Search the logs for recent entries for the node e.g
  * `journalctl -r --since=2025-12-01 --grep=firebase | grep esp32-4c6ff6 | head -20` to search for firebase references to the node
* If none show up, 
  * check that allowedNodes in frugal-iot-server/config.d/organizations/varta.yaml is either commented out, or lists the node. 
-->

### Diagnosing the Node

Watch the node's serial output (PlatformIO: Monitor, 460800 baud) with debug flags turned on for the area you suspect.

#### Debug flags in `platformio-local.ini`

* Copy `templates/platformio-local.ini.template` from the library to `platformio-local.ini` beside `platformio.ini`.
* Uncomment or add flags under `build_flags_local` in its `[common]` section; they apply to every env.
* It is loaded by `extra_configs = *-local.ini` and is in `.gitignore`, so `platformio.ini` stays untouched.
* It never reaches an OTA build.
* `platformio.ini`'s `build_flags_frugaliot` still lists the flags, but is deprecated for this: set them in `platformio-local.ini` instead.
* If using Arduino IDE: uncomment or add `#define FLAG` near the top of the sketch's `platform.h`, which the library includes. On ESP8266 this needs the example's `X_<sketch>.ino.globals.h` renamed to drop the `X_`.
* Full list: [Debug Flags](https://github.com/mitra42/frugal-iot/blob/main/CLAUDE.md#debug-flags) in the library's `CLAUDE.md`.

#### Which flag

* Connecting to WiFi: `-D SYSTEM_WIFI_DEBUG`
* Captive portal: `-D SYSTEM_CAPTIVE_DEBUG`
* MQTT connection and enrolment: `-D SYSTEM_MQTT_DEBUG`
* Messages received, sent or looped: `-D SYSTEM_MESSAGE_DEBUG`
* Node not appearing on the dashboard: `-D SYSTEM_DISCOVERY_DEBUG`
* Sensor on I2C not found: `-D SYSTEM_I2C_DEBUG` (scans the bus and lists what answers)
* Sleep, power modes and power pins: `-D SYSTEM_POWER_DEBUG`
* Time / NTP: `-D SYSTEM_TIME_DEBUG`
* Over-the-air updates: `-D SYSTEM_OTA_DEBUG`
* Stop OTA overwriting what you just flashed: `-D SYSTEM_OTA_PAUSE`
* LoRa mesh: `-D SYSTEM_LORAMESHER_DEBUG`
* Local discovery between nodes (mDNS): `-D SYSTEM_MDNS_DEBUG`
* RS485 / Modbus sensors: `-D SYSTEM_MODBUS_DEBUG`
* Filesystem and saved config: `-D SYSTEM_FS_DEBUG`
* Crashes after running a while: `-D SYSTEM_MEMORY_DEBUG`
* A specific sensor: its own flag, e.g. `-D SENSOR_SHT_DEBUG`, `-D SENSOR_DS18B20_DEBUG`

### Diagnosed ... next steps

#### Server is down 
Only superuser can restart it  BUT it should restart automatically, so the real question is why its crashing
#### Mosquito is down
We've actually never seen it go down ... but can only be restarted by super user 

