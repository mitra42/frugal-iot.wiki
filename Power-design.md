# Frugal IoT - power design

This document is a working document for designing power systems for Frugal IoT sensors.

A lot of the cost of sensors can be the power system.
For this project to succeed we need affordable solutions for a variety of scenarios.

#### Goals are:

* An appropriate level of reliability for the situation.
* Not adding unnecessary costs to simple scenarios.
* Being able to assemble in-country from easily available parts. 
* In particular to avoid shipping batteries more than necessarily - they are heavy, and often get stuck in customs, or subject to import duty, and may have safety regulations for air shipping.

#### Some typical scenarios include

* The simplest - the sensor can be rung from a USB power supply off the mains. 
* Powered by a swap-able battery pack, that is recharged back at base.
* Powered from a nearby solar panel. 

#### Design ideas that come from the Goals and Scenarios

* Use off the shelf boards, ideally with zero custom PC design/etch/build. 
* Use ubiquitous 18670 batteries
* Separate sensor from power, so for the simple scenario a sensor+dev board with a USB socket/cable is sufficient and incurs no extra costs.
* Build a unit that can be powered by a solar panel, and power the sensor via its USB.

## Straw person design - please critique ! 

My initial idea is ...

![197D49E5-DCAD-4465-B694-A370249F0973_1_102_a](https://github.com/user-attachments/assets/93cd6cdb-f9af-4007-abe8-3deea43ffd03)

where: 
* Solar panel is off the shelf low voltage 4-6V - lots of suppliers, 1W costs about €2 and 4W cost about €4 
* Board A is a solar panel to battery charger, for example [this one](https://www.aliexpress.com/item/1005006140602839.html?), based on the CN3163 is €0.93, or [this one](https://www.aliexpress.com/item/1005006628444685.html)