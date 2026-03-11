# Frugal IoT - Sonoff switches

Sonoff Basic switches are a great solution for basic power control - lights, fans etc. 

They can be purchased online, I get them currently (Nov 2025) from about [€4](https://www.aliexpress.com/w/wholesale-sonoff-basic.html), including shipping to Australia. 

For other countries: Indonesia - plenty of suppliers on Tokopedia: [~90k IDR](https://www.tokopedia.com/search?st=&q=sonoff basic r4); 

Both the R2's and R4's work well. The main differences are.

| | R2 | R4 | Notes |
|-|----|----|-------|
|LEDs| 2 | 1 | The second R2 LED just shows when its activated |
|Memory| 1Mb | 4Mb | 1mb is too small for OTA |
|OTA| No | Yes |

At the moment the R4's are only a little more expensive, so the OTA capability makes them preferably for me.

Some of the other Sonoff products may work well, but I have yet to try them and would appreciate reports (feel free to edit this page).

As far as I'm aware, competing projects - e.g. [the TUYA series](https://www.aliexpress.com/w/wholesale-tuya-smart-switch.html?), 
are not programmable. 

Before I describe how to program them, I want to thank Jonathan Semple for suggesting them, and porting Frugal IoT to them - it only took a few lines of code, and was a good test of the system. 

For any questions or problems see [Issue 108](https://github.com/mitra42/frugal-iot/issues/108)

## Programming Sonoff Basic R2

Follow the instructions at [Programming and Configuring a Device on PlatformIO or Arduino IDE](https://github.com/mitra42/frugal-iot/wiki/Programming-and-configuring-a-device-on-PlatformIO-or-ArduinoIDE) to set it up. 

The example to clone for this sensor is examples/sonoff

But ... its not as simple as plugging a cable in. 

### Prerequisites

#### FTDI programmer.

<img width="105" alt="image" src="https://github.com/user-attachments/assets/c83d7720-9db1-40a6-ad6e-210ca6c7c186" />

An FTDI programmer converts the signal from a USB port, to the levels needed for programming. 

I used one I got on [AliExpress for about €1](https://www.aliexpress.com/item/1005007395673301.html), 
others should work the same, but check the pinout matches, or adjust the cable accordingly. (Indonesia: tokopedia [17k5 IDR](https://www.tokopedia.com/arttechno/module-ft232rl-ftdi232-ft-232-rl-program-esp32-esp-32-cam-camera-arduino-prominii-sysmin-etc-usb-to-serial-ttl)

Left to right: DTR RXD TXD 5V CTS GND

#### FTDI to Sonoff cable

<img width="376" alt="sonoff pinout" src="https://github.com/user-attachments/assets/dd35d0f2-7591-4d83-9a87-e6638574cf16" />

The Sonoff pinout is not the same as the common FTDIs so a matching cable is required. 

You can make up a cable in many ways, I used a ribbon cable I already had, prized the per-cable sockets out of the header, and rearranged them. This sounds tough, but was a 10 minute task. 

<img width="293" alt="image" src="https://github.com/user-attachments/assets/c5353ce6-b932-44e3-87fe-8d810895b097" />

#### Step 1: Dismantle the switch
Easy to do, the base just pops off. 

![sonoff dismantled](https://github.com/user-attachments/assets/385c22fb-a22c-4478-a6c5-fe6cea2642dd)

The programming pins can be seen at the top right.  Some people recommend soldering a socket there, but unless you plan ongoing development on one device it really isn't necessary. 

## Step 2: Programming


https://github.com/user-attachments/assets/5d1b7e59-9709-4349-acb8-ff0cc3228974

Programming is a little tricky - you have to, in order:
* Make sure it is disconnected from mains power ! 
* Press and hold the Sonoff button
* Insert the cable - making sure its the correct orientation - the GND on the Sonoff R2 and R4 is closest to the end of the board, use slight pressure to keep the pins in contact with the holes. 
* Release the Sonoff button 
* Upload from Arduino IDE or PlatformIO

## Step 3: Wiring for mains
![IMG_1723](https://github.com/user-attachments/assets/a624d260-cae7-497f-b881-aa68edae0946)

I cut a standard extension cord in the middle and wired the live and neutral to the input and output connectors of the Sonoff. 
In Australia we have a ground wire which I left intact and running behind the Sonoff (green and yellow cable, not easily visible in the picture above).

## Step 4: Test it

<img width="587" alt="image" src="https://github.com/user-attachments/assets/368e6252-d3d5-4b99-9bda-db9fde18e3fa" />

Connect a light, or similar to the extension cord. 

The Sonoff should connect to your WiFi the same as any other Frugal IoT device, on your phone, open WiFi Settings and look for the sonoff's WiFi - should start esp32 for Sonoff R4 (or esp8266 for Sonoff R2). When you connect to it, a captive portal should pop up. Choose your wifi from the dropdown at the top - enter the password and click "Set WiFi". 

<img width="231" height="377" alt="image" align="right" src="https://github.com/user-attachments/assets/c82f1b0e-67ba-42a5-8c6e-765fd2603162" />

Then connect back to your normal WiFi, and navigate to frugaliot.naturalinnovation.org -> dashboard -> log in -> Select your organization and project, and you should see your Sonoff appear. 

Clicking the down arrow next to the `Relay` and the box should turn the light on or off. 

Or, open the Control and you will see a control that can be used to for example turn the light on or off when the temperature (from another device) is greater than 29 +- 1 (i.e. turn on at 30, turn off at 28).  

Step 5: Test manual control

If you click the button, the Sonoff toggles the state of the light between on and off. It will switch into manual mode, so that it is no longer paying attention to the control, and this is indicated by the LED turning on. 

To go back into automatic mode, press and hold the switch a little longer, the LED should turn off, and the light will either be on or off depending on the Control settings (from Step 4). 


