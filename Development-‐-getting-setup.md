If you want to participate in development, either of your own nodes, or of the library ...

What you need will depend on what you plan on doing - which I fit into three rough categories i.e. do you want to.
* Assemble an existing project, such as a Temperature sensor, or program a Sonoff. 
* Develop a new node, for example you want to build a node with temperature, humidity soil and pressure. 
* Work on the library and core itself. 

section                       | Assemble                   | Develop a node                                   | Library and core
------------------------|----------------------------|--------------------------------------------------|----------------- 
Tools                   | See the how-to guides      | Most of the tools below                          | Ditto
Dev boards & sensors    | See the how-to-guides      | Just the dev board and sensor you are working on | A good range as suggested below
Software platform (IDE) | Arduino IDE or Platform IO | Platform IO though Arduino IDE might work        | PlatformIO
Software configuration  | See how-to-guides          | See below                                        | See below


## Tools and related consumables

If I wanted to be able to work on a fairly wide range of hardware, here is what I would personally recommend having.  I’ve provided sources and prices where I know them - I tend to buy on AliExpress, but none of the brands and tools are brand specific so you can buy wherever convenient (especially if the prices below are no longer current). 

Item | Cost | Notes  
-- | -- | --
Soldering Iron |~€10 | Any one with fine bits (I would not recommend the one I purchased as bits were not available). 
Soldering magnifier and clips | [€7.00](https://www.aliexpress.com/item/1005005300812323.html) | You really need an extra pair of hands
Solder Mat | [€2.04](https://www.aliexpress.com/item/1005005241808257.html) | Solder splashes damage desks
Sharp knife | [€1.39](https://www.aliexpress.com/item/1005003944931948.html) | I find a small really sharp knife, like that shown is important for clearing solder mistakes etc
Diagonal Pliers | [€2.97](https://www.aliexpress.com/item/1005008516076700.html) | Pretty much anything will do, mostly for cutting and stripping wires, sine most wire strippers don't do small wires well.
Drill and bit || If you want to add external aerials to boxes 
Multimeter | [€3.80](https://www.aliexpress.com/item/1005006866112136.html) | Doesnt have to be fancy, I prefer the non-auto-ranging type.
USBC power measurement | [€5.65](https://www.aliexpress.com/item/1005007054185922.html) | if you want to test power requirements or work on power, I have the KWS-2302C
Philips screwdriver | | 
Heat shrink + heat gun | [€7.84](https://www.aliexpress.com/item/1005007094068304.html) | heat shrink is used to insulate solder joints, you can use a hair dryer if necessary but it tends to heat, and risk damaging, everything around it.  
Solder sucker | [€2.35](https://www.aliexpress.com/item/1005006000431903.html) | Because we all make mistakes
Cable/zip ties | [€1.16](https://www.aliexpress.com/item/4000811286458.html) | to hold things together, and relieve strain - get the smallest ones.  
Velcro cable ties | [US7.65](https://www.amazon.com.au/VELCRO-Brand-Reusable-Fastening-Organizing/dp/B001E1Y5O6) | You can certainly get cheaper, but I keep coming back to these ones. 
FTDI programmer | [€1.28](https://www.aliexpress.com/item/1005007395673301.html) | For programming sonoffs
USB power supply | |
USB cables | | Make sure they will do data as well as power - USB-C and USB-A to whatever your laptop has
USBA-USBC adapter | [€0.92](https://www.aliexpress.com/item/1005007054537597.html) | My laptop is USBC (Mac) so these are helpful
I2C cables | [€2.34](https://www.aliexpress.com/item/1005001649158434.html) | You want SH1.0 4P for the lolin or Lilygo boards
Total      | ~€54.60 | 

## Parts for sensors
#### Development boards: 

See  [supported hardware](https://github.com/mitra42/frugal-iot/wiki/Supported-Hardware) where you will find a list of boards currently tested. There is a note at the bottom for recommended ones, and I would recommend getting a couple of each since there is nothing more annoying than frying a board, and not having a $5 replacement!  My current go-to's for development are [Super Mini Pro](https://www.aliexpress.com/item/1005009897797706.html) because its antenna gives decent wifi range and the [Songxin C3 + OLED](https://www.aliexpress.com/item/1005008079598101.html) because the small OLED helps debugging, but any ESP32 dev board should work fine.

Get three of the [Lilygo T3S3](https://www.aliexpress.com/item/1005004627139838.html) or [Heltec](https://www.aliexpress.com/item/1005008289472407.html) if you want to test LoRa mesh networking. 

#### Sensors
This will depend what you want to measure.  I generally develop and test on the [SHT30](https://www.aliexpress.com/item/1005009943087915.html). I often develop cheap ones but for deployment prefer this one, with about a 1 meter cable.

You will want at least one sensor that returns analog. I test on the [capacative soil moisture detector](https://www.aliexpress.com/item/1005007353966390.html). 

See  [supported hardware](https://github.com/mitra42/frugal-iot/wiki/Supported-Hardware) for other options.

#### Actuators

I would recommend getting a few of the [Sonoffs R4 Basic](https://www.aliexpress.com/item/1005006186414209.html). The R2 is too small for OTA, and the R3 is not easily programable. Note that the FTDI tool shown above is needed for programming.

See  [supported hardware](https://github.com/mitra42/frugal-iot/wiki/Supported-Hardware) for other options.

#### Enclosures

I have had good results with the range of ABS boxes from Vance. They come in different sizes, e.g. [61x36x22 for €0.30 plus shipping](https://www.aliexpress.com/item/1005008685113834.html) which is a good width for most development boards.  Because shipping costs more than the product on boxes, it might be worth looking locally, or buying a larger quantity. 

More recently I've taken to using 40mm pipe with [end-caps](https://www.aliexpress.com/item/1005009467392619.html) because its available anywhere.  

#### Power

I have built a variety of power solutions - see [Power Design](https://github.com/mitra42/frugal-iot/wiki/Power-design) for the breakdown. 

For development, a USB cord to your laptop works fine. Do not assume nodes will work with power-banks, the banks turn off at the low current that a node draws, so rarely work. 

## Software etc.

While the system works on Arduino IDE, for anything more than just flashing an existing application to a node, I recommend going directly to either PlatformIO which is (free).

There are tutorials online for installing Visual Studio, and adding platformio, such as [this](https://randomnerdtutorials.com/vs-code-pioarduino-ide-esp32/). 

Note that there is "Platformio" and "Pioarduino", they are almost identical, Frugal IoT should work with both, but we test on PlatformIO. Do *NOT* install both, they clash. 

How you configure your code will depend on whether you want to develop a node, or work on the library itself.  
Working on the library is slightly more complicated and the differences are flagged below. 

This is my setup - and if you find a better, or just alternative, way of doing it then please feel free to add it here. 

**For either working on your node, or on the library**

Open Visual Studio, click the Home icon (bottom left); `New Project`; call it whatever you want, we'll assume below it is called `YourProjectName`

If you want to test with Arduino IDE as well, then put it in `Documents/Arduino/` as it tends to be fussy about project location.

Once the project opens, add files to `/data` for the wifi routers you use frequently, for example a file called `wifi.My Home` with content `foobar` will connect to your `My Home` WiFi with `foobar` as the password. 

You can flash this to each of your devices, and it survives flashing new code.

**Just for developing on the library**

In your terminal cd into `lib` and clone `https://github.com/mitra42/frugal-iot`. 
<p> You can do this in PlatformIO directly:
<img width="15" height="16" alt="Source control" float="left" src="https://github.com/user-attachments/assets/bc6097ab-0f91-488a-a765-9888c24b3cb3"/>
<!--...--><img width="16" height="16" alt="..." float="left" src="https://github.com/user-attachments/assets/15d3ff0a-6bec-4920-8106-91e9b9615404"/>
`Clone`
`https://github.com/mitra42/frugal-iot`
Pick the `YourProjectName`/`lib`. 

Or from the command line on Macs or Linux.
```
cd YourProjectName/lib
git clone https://github.com/mitra42/frugal-iot
```

This downloaded library will override the library automatically installed during builds.

**For working on your node**

Copy an example e.g. all the files in `https://github.com/mitra42/frugal-iot/tree/main/examples/sht` to `YourProjectName`, 
you can edit this for your current application.

Sometimes its easier to clone the whole git repo and then copy the `examples/sht` directory from it. 

**To work on your node, and the library, for example developing a sensor and its example**

* Copy an example
* Create a `lib` directory
* `cd lib`; `git clone https://github.com/mitra42/frugal-iot Frugal-IoT`

**YourProjectName** 
* `data`       Top of tree of configuration flashed to file system on device - overwritten during operations
  * `wifi.My Home`     Pre defined wifi access points - note these can be added to from captive portal
* `lib`            Local copy of the library if you are developing the library.
  * `Frugal-IoT`     Cloned as noted above
    * `docs`           Obsolete and being merged into the wiki - ignore this directory
    * `examples`       Examples that ship with the library
      * `sht30`        Example for SHT30 sensors
        * `platformio.ini`  Specific configuration file with build instructions for the SHT30 example
        * `sht30.ino`  The main C++ file for the SHT30 example
    * `src`            The library source files - documented elsewhere **(TODO find where!)**
    * `library.json`   Update this if push a new version - used by PlatformIO
    * `library.properties` Update this if push a new version - used by Arduino IDE
* `yourproject.ino`  The main part of your project
* `control_foo.cpp`  Additional files
* `platformio.ini`   Configuration for the app you are working on, modified as noted above.
* `platformio-local.ini` Additional configuration used while debugging 
* `platformio-secrets-local.ini`  The enrolment secret for the project

TODO add instructions for creating `platformio-local.ini` and `platformio-secrets-local.ini`

Sorry it is this complex, I haven't found a better way of working on github libraries within platformIO.

### Some problems we've seen in getting setup. 

These are necessarily brief answers, feel free to reach out if they are not clear. 

Error   |Explanation|Solution
--------|-----------|------------
| | 

#### How to fix the cases above

## Developing on the server, logger and client

While it is a lot less likely that you'll do development work on the server, it is necessary to have a server running if you want to develop on the client. 

The documentation before is based on Visual Studio (and only tested on Macs), I used to use JetBrain's WebStorm and it should work fine in that, or your favorite IDE.

#### Clone the repos and open it .... 
<p>You can do this in Visual Studio directly:

Visual Studio -> File/New Window ->
<img width="15" height="16" alt="Source Control" float="left" src="https://github.com/user-attachments/assets/bc6097ab-0f91-488a-a765-9888c24b3cb3"/>
<img width="16" height="16" alt="..." float="left" src="https://github.com/user-attachments/assets/15d3ff0a-6bec-4920-8106-91e9b9615404"/>
`Clone`
`https://github.com/mitra42/frugal-iot-client`

Pick a directory for this. 

Then follow the same process, in a new window, to clone `frugal-iot-logger` and `frugal-iot-client` into directories next to it. 

Your tree should look like ....
```
📁 YourDirectory
  📁 frugal-iot-client
  📁 frugal-iot-logger
  📁 frugal-iot-server
```
The server needs to know to use a local copy of the logger and client. 

```
cd "Your Directory" 
git clone "https://github.com/mitra42/frugal-iot-server"
git clone "https://github.com/mitra42/frugal-iot-client"
git clone "https://github.com/mitra42/frugal-iot-logger"
# Install the server's dependencies
cd frugal-iot-server
npm install
# Check it has installed second unneeded copies of frugal-iot-logger and frugal-iot-client
ls -ald node_modules/frugal*
cd ../frugal-iot-logger && npm link
cd ../frugal-iot-client && npm link
# Must do these in one step as it mucks up the other
cd ../frugal-iot-server && npm link frugal-iot-logger frugal-iot-client
# Now check the links are there
ls -ald ~/git/github_mitra42/frugal-iot-server/node_modules/frugal*
```

You should now be able to open the frugal-iot-server in a Visual Studio window, 
`Run` -> `Add Configuration`
You want `Node launch` and point it at `frugal-iot-server.js`
Then `Run` -> `Run without Debugging`

This should start a local server, talking to the MQTT broker at `frugaliot.naturalinnovation.org`, the window should show it connect and start receiving the topics that the logger needs access to.

## Developing on the client

Navigate to the Visual Studio window you opened in `frugal-iot-client`

If you open a browser window - and I recommend using `Chrome`, you can navigate to `localhost:8080`. 
I suggest also going to `Chrome`->`View`->`Developer`->`Developer Tools` where you'll see MQTT messages (and errors) in the Console

This should prompt you to `login` or `register`. 

Currently (and this will change) you can just `Register` and then `Login` with this new `Username` and `Password` (later there will be an approval step added). It is important to note, this is registering on your local box, not on the `frugaliot.naturalinnovation.org` server. 

For permissions to work properly - register on the server, then register with the SAME username and password on the local server.

If you make any changes to client files and reload the browser window, these should show up immediately as the new file will be served by your local server. 


## Contributing your work back

GitHub unfortunately has pretty poor work flow for contributing back. 

* you need a github account (free) if you do not already have one; 
* Go to the repo - lets say `https://github.com/mitra42/frugal-iot-client`
* Click "Fork" to make a copy of this repo to your account.

Now to link your existing work to this repo ..
* At the command line
* `git remote rename origin upstream`
* `git remote add origin https://github.com/YOUR-USERNAME/frugal-iot-client.git`

Now put your edits on your fork
* `git add .`  # Add the files you have changed 
* `git commit "Short description of change"`
* `git push`   # Push the changes

Now login to your fork of the repo 
* https://github.com/YOUR-USERNAME/frugal-iot-client
* You should see a banner saying your version is ahead of the main repo and a place to `contribute` 
* This opens a PR, and triggers one of the admins to accept it
