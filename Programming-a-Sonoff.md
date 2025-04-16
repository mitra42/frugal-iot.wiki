# Frugal IoT - Sonoff switches

Sonoff Basic R2 switches are a great solution for basic power control - lights, fans etc. 

They can be purchased online, I get mine from [Ali Express](https://www.aliexpress.com/w/wholesale-sonoff-basic-r2.html), prices currently (March 2025) are about €4 including shipping to Australia. 

Some of the other Sonoff products may work well, but I have yet to try them and would appreciate reports (feel free to edit this page).

As far as I'm aware, competing projects - e.g. [the TUYA series](https://www.aliexpress.com/w/wholesale-tuya-smart-switch.html?), 
are not programmable. 

Before I describe how to program them, I want to thank Jonathan Semple for suggesting them, and porting Frugal IoT to them - it only took a few lines of code, and was a good test of the system. 

For any questions or problems see (Issue 108)[https://github.com/mitra42/frugal-iot/issues/108]

## Sonoff compatible build

I use the following lines in my `_locals.h` file

```
#define SONOFF_R2 "Sonoff basic R2"
...
#ifdef SONOFF_R2
  #ifndef ESP8266
    #error should be using ITEAD_SONOFF in the IDE which defines ESP8266 even though the Sonoff R2 is ESP8285
  #endif
  #define ITEAD_SONOFF
  #define SYSTEM_DISCOVERY_DEVICE_DESCRIPTION SONOFF_R2
  #define ACTUATOR_RELAY_WANT
  #define SYSTEM_WIFI_PROJECT "lotus"
  #define ACTUATOR_LED_WANT
  #define SYSTEM_WIFI_DEVICE "Sonoff switch"
#endif
```
If using platformio (instead of Arduino IDE), instead of the `#define SONOFF_R2` I added the following to `platformio.ini` 
```
[env:sonoff]
platform = espressif8266
; Note that `board=sonoff_basic` did not work, it complained about a Wire library which we aren't using
board = esp01_1m
; The monitor port is as discovered when I plugged my FTDI programmer in, I don't know if this is unique for each programmer. 
monitor_port = /dev/cu.usbserial-A5069RR4
; This flash_mode is crucial, it will report problems reading flash and fail to run without it.  
board_build.flash_mode = dout
build_flags = 
    -D ESP8266
    '-D SONOFF_R2="Sonoff R2 switch"'
```

## Programming Sonoff Basic R2

### Prerequisites

#### FTDI programmer.

<img width="105" alt="image" src="https://github.com/user-attachments/assets/c83d7720-9db1-40a6-ad6e-210ca6c7c186" />

An FTDI programmer converts the signal from a USB port, to the levels needed for programming. 

I used one I got on [AliExpress for about €1](https://www.aliexpress.com/item/1005007395673301.html), 
others should work the same, but check the pinout matches, or adjust the cable accordingly. 

Left to right: DTR RXD TXD 5V CTS GND

#### FTDI to Sonoff cable

<img width="376" alt="sonoff pinout" src="https://github.com/user-attachments/assets/dd35d0f2-7591-4d83-9a87-e6638574cf16" />

The Sonoff pinout is not the same as the common FTDIs so a matching cable is required. 

You can make up a cable in many ways, I used a ribbon cable I already had, prized the per-cable sockets out of the header, and rearranged them. This sounds tough, but was a 10 minute task. 

<img width="293" alt="image" src="https://github.com/user-attachments/assets/c5353ce6-b932-44e3-87fe-8d810895b097" />

#### Step x: Dismantle the switch
Easy to do, the base just pops off. 

![sonoff dismantled](https://github.com/user-attachments/assets/385c22fb-a22c-4478-a6c5-fe6cea2642dd)

The programming pins can be seen at the top right.  Some people recommend soldering a socket there, but unless you plan ongoing development on one device it really isn't necessary. 

## Step x: Programming


https://github.com/user-attachments/assets/5d1b7e59-9709-4349-acb8-ff0cc3228974

Programming is a little tricky - you have to, in order:
* Make sure it is disconnected from mains power ! 
* Press the Sonoff button
* Insert the cable - making sure its the correct orientation, use slight pressure to keep the pins in contact with the holes. 
* Release the Sonoff button 
* Upload from Arduino IDE or PlatformIO

## Step x: Wiring for mains
![IMG_1723](https://github.com/user-attachments/assets/a624d260-cae7-497f-b881-aa68edae0946)

I cut a standard extension cord in the middle and wired the live and neutral to the input and output connectors of the Sonoff. 
In Australia we have a ground wire which I left intact and running behind the Sonoff (green and yellow cable, not easily visible in the picture above).

## Step x: Test it
<img width="587" alt="image" src="https://github.com/user-attachments/assets/368e6252-d3d5-4b99-9bda-db9fde18e3fa" />

Connect a light, or similar to the extension cord. 

The Sonoff should connect to your WiFi the same as any other device (i.e. either preprogrammed in `_locals.h` or via the captive portal). Once connected, you'll see a box in the UX. 

Clicking that `Relay` box should turn the light on or off. 

It should work with the standard controls (included on any device - including the Sonoff - with for example `CONTROL_HYSTERISIS_WANT`). 

The control infrastructure works, i.e. it is perfectly possible to have a fan that turns on when for example temperature exceeds 30°, but is still one of the less developed parts of the Frugal-IoT project.


