# Frugal IoT - Sonoff switches

Sonoff Basic R2 switches are a great solution for basic power control - lights, fans etc. 

They can be purchased online, I get mine from [Ali Express](https://www.aliexpress.com/w/wholesale-sonoff-basic-r2.html), prices currently (March 2025) are about €4 including shipping to Australia. 

Some of the other Sonoff products may work well, but I have yet to try them and would appreciate reports (feel free to edit this page).

As far as I'm aware, competing projects - e.g. [the TUYA series](https://www.aliexpress.com/w/wholesale-tuya-smart-switch.html?), 
are not programmable. 

Before I describe how to program them, I want to thank Jonathan Semple for suggesting them, and porting Frugal IoT to them - it only took a few lines of code, and was a good test of the system. 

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

** IMAGE NEEDED **

#### Step x: Dismantle the switch
Easy to do, the base just pops off. 

![sonoff dismantled](https://github.com/user-attachments/assets/385c22fb-a22c-4478-a6c5-fe6cea2642dd)

The programming pins can be seen at the top right.  Some people recommend soldering a socket there, but unless you plan ongoing development on one device it really isn't necessary. 

## Step x: Programming

![5FE864EE-1DE0-40DD-9148-0CD2DBB9FADA_1_106_c](https://github.com/user-attachments/assets/b7bcd740-8ac5-4f49-85c2-0bc5ec5ef1cf)
