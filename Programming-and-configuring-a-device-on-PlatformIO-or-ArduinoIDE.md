# Frugal‐IoT: Programming and configuring a device on PlatformIO or ArduinoIDE

If you want to program and configure a device .... 

## Programming the device

The board can be programmed using either the Arduino IDE or Visual Studio with PlatformIO, or if the code is already compiled using the web interface. 

The instructions for using them are quite different.  We recommend PlatformIO for most developers, but Arduino IDE is simpler, especially if you just want to flash an existing example to a device.   

I have *not* had time to document installation instructions for these two programming tools (due to lack of time) though if anyone else wants to add a Wiki page I'll be happy to link it here. 

Start with choosing what example you want to install.

Notes below assume you picked the SHT temperature and humidity sensor, but instructions are the same for other sensors. 

### Flash via the web User Interface
* On a laptop (sorry, this can't work on a phone)
* Log into the dashboard and select your organization
* Click on the `⚙` icon to access the Admin page
* Look for the `OTA` section, this gives a list of firmware images already uploaded. 
* Click the `⚡` icon for the matching file, e.g. to flash an `SHT` on to a `S2 mini` the file is `sht_s2_mini`
* If you don't see the `Flash over USB` section, then you need to ask an Admin for permissions to `OTAFLASH`
* Plug the board into your USB and click `Connect board`
* Click Flash - you should see it uploaded and then the board will reset and you'll see debugging information (if any)

### Flash an app on PlatformIO 
* If anyone wants to create, or link to, a page on how to install PlatformIO please feel free to!
* Home 🛖 icon at bottom left
* `New Project`, when prompted select board - and `framework`=`arduino` though we'll override them later.
  * Lets assume you call it `xyz`
* Replace contents of `xyz.ino` with `https://github.com/mitra42/frugal-iot/blob/main/examples/sht30/sht30.ino`
* Delete `src/main.cpp`
* Replace contents of `platformio.ini` with `https://github.com/mitra42/frugal-iot/blob/main/examples/sht30/platformio.ini`
* When you save it, expect it to take a while to install libraries, it should finish with `Project has been successfully updated!`
* In the dropdown in the middle of the bottom-bar, select which board you want to use 
  * If your dev board is not listed, you’ll need to edit platformio.ini to add it
  * If you add a new board, please open a [new issue](https://github.com/mitra42/frugal-iot/issues/new) and post your board definitions.
* Plug in your device and select the plug icon in the middle of the bottom bar (NOT the similar one on the left) 
* It should pop up a dialog to choose the port you are connected to 
  * if its not clear which it is, then unplug / replug your device and you should see it appear / disappear from the options. 
* Click build `✔︎` (bottom left) and it should compile (takes a few minutes, especially the first time) and report `SUCCESS`
* Click flash `→` (bottom left) and it should flash to your device and tell you it is resetting it. 
* Click the other, left-most, plug icon and you should see the debugging output from your board. 

**Troubleshooting**
On the `S2 mini` which we use for a number of projects, we have found new ones won't flash the first time. To fix this, push the "0" switch (not the one labeled `rst`) while plugging in the USB. We've seen this on two boards now, and after the first flash (holding the button) we never saw the problem again, and didn't need to hold the button. 


### Flash an app on Arduino IDE

* If anyone wants to create, or link to, a page on how to install Arduino IDE (or edit this) please feel free to!
* If you haven't already done so, go to `Settings` > `Additional Board Manager`
  * Add `http://arduino.esp8266.com/stable/package_esp8266com_index.json,https://espressif.github.io/arduino-esp32/package_esp32_index.json`
* `Library Manager` (from sidebar)  
  * search for `Frugal-IoT` - `Install`
  * it will prompt to install dependencies - agree
  * It should now show up in the list of libraries
  * Click the `...` -> `Examples` -> `Sht30` and you should see a simple, but complete, sketch for the sensor.
* `✔︎` (top left) and it should compile
* Plug in your device, select the board and port
* Under `Tools`
  * `Board` and select your board. 
  * `Port` choose the serial port 
  * `Upload Speed` 460800 
* `→`(top left) and it should flash
* Click the "O-" Serial Monitor icon to see the debugging

## Configuring your device

Your device should be live now, and you'll be watching it initialize and try (and fail) to connect to WiFi. 

* On your phone or laptop - open the WiFi Settings,
* Look for a new network like `sht 1a2b3c` and connect to it
* Your phone should put up a captive portal - this can take a minute (especially on iPhone) 
![Captive Portal](https://github.com/user-attachments/assets/1061b7d7-7eec-4e78-9fc1-082c86a308f9)
* Pick your WiFi from the drop-down and enter its password
* Enter the name of your project, pick `dev` for now unless you’ve arranged for a different project name.  
* At the moment, if you want your own project, see [How to add a project](https://github.com/mitra42/frugal-iot/wiki/How-to-...#adding-a-project)
* Give your device a short name, and a longer description
* Hit `SAVE` - the portal should say `Settings Updated`

## Accessing the User Interface

* Connect your phone|laptop to your regular WiFi
* Navigate to [text](https://frugaliot.naturalinnovation.org/)](https://frugaliot.naturalinnovation.org/)and choose `dashboard`
<img width="513" height="450" alt="image" src="https://github.com/user-attachments/assets/0c7778d9-8cdf-47dd-a81f-0731e9eff9de" />

* `Register` if you haven’t already done so, and then 
* `Login`
* Select organization “dev” and project “dev” and your device should show up. 
<img width="489" height="669" alt="image" src="https://github.com/user-attachments/assets/890cde04-83c7-4810-8211-ee2d1da99624" />

* Click the graph icons and you'll see a graph
<img width="501" height="209" alt="image" src="https://github.com/user-attachments/assets/d4215aef-7187-4f5a-8edd-f588c2238e1e" />

* Once its been operating for a day, you can click `⬅︎` to get older data (one click per day).
<img width="506" height="224" alt="image" src="https://github.com/user-attachments/assets/ea0107cc-e182-42e6-8801-d09264850ed2" />

### Add to your home screen

The interface works better, when its accessed directly rather than the browser. You can add it as a web app on both iPhone and Android. 

#### On iPhone

1 | 2 | 3 | 4 | 5 |
--|---|---|---|---|
<img width="144" height="316" alt="screenshot login" src="https://github.com/user-attachments/assets/7e5e731b-1bf7-4803-bdc1-c81ffc7d99bb" />|<img width="144" height="316" alt="screenshot dash" src="https://github.com/user-attachments/assets/67cf5a46-cb6e-4912-a2d1-79e4c7ebdaae" />|<img width="144" height="316" alt="screenshot share" src="https://github.com/user-attachments/assets/b138c88d-0000-47c1-bd35-de312ccfffbd" />|<img width="144" height="316" alt="screenshot share 2" src="https://github.com/user-attachments/assets/4c98b5ac-12e4-4f55-a921-883e6a04c2c0" />|<img width="144" height="316" alt="screenshot name" src="https://github.com/user-attachments/assets/c795e961-d5f1-4af6-972a-ad41602ac520" />|
585 * 1266

* Access https://frugaliot.naturalinnovation.org, click on "Dashboard" and Login (or register, and then Login)
* Click the `...` and then `Share`
  * It *should* show the Frugal IoT logo, sometimes we just see a `F` icon, and think this is when not logged in. 
* then `...` 
* then `Add to Home Screen`
* Enter a name and save it.

#### On Android

The process should be almost the same, but it would be great if someone could send us screen shots and step by step instructions.
 


### Getting help

If you get stuck - please [open an issue on Github](https://www.github.com/mitra42/frugal-iot/issues/new). you will need an account, but its free. 
